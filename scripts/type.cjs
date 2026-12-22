const fs = require('node:fs')
const os = require('node:os')
const {execFileSync} = require('node:child_process')
const path = require('node:path')

function positive(x) {
  if (!Number.isFinite(x) || x <= 0) throw Error('Expected positive number: '+x)
  return x
}

// ---- external Poppler tools (PATH, *.exe on Windows, or env override) -----

function runTool(name, envName, args) {
  const custom = process.env[envName]
  const bins = custom ? [custom] : process.platform === 'win32' ? [name+'.exe', name] : [name]
  for (const bin of bins) {
    try { return execFileSync(bin, args, {encoding: 'utf8'}) } catch (e) {
      if (e.code === 'ENOENT' || e.code === 'EACCES') continue
      throw Error(name+' failed: '+String(e.stderr || e.message).trim().split('\n')[0])
    }
  }
  const hint = process.platform === 'win32'
    ? 'winget install oschwartz10612.Poppler'
    : process.platform === 'darwin' ? 'brew install poppler' : 'apt install poppler-utils'
  throw Error('Cannot find '+name+' in PATH ('+hint+'). Or set '+envName+' to its full path.')
}

// ---- font lookup: a TTF/OTF path, or a family name resolved on macOS / Windows / Linux

const FONT_ALIASES = {
  times: ['timesnewroman', 'times', 'liberationserif', 'dejavuserif', 'tinos', 'notoserif'],
  arial: ['arial', 'arialmt', 'liberationsans', 'dejavusans', 'arimo', 'notosans', 'helvetica'],
  courier: ['couriernew', 'courier', 'liberationmono', 'dejavusansmono', 'cousine', 'notosansmono'],
  calibri: ['calibri', 'carlito'],
  cambria: ['cambria', 'caladea'],
  georgia: ['georgia', 'gelasio'],
  helvetica: ['helvetica', 'arial', 'liberationsans', 'dejavusans'],
  verdana: ['verdana', 'dejavusans'],
}
const normFont = s => String(s).toLowerCase().replace(/[^a-z0-9]/g, '')

function fontDirs() {
  const home = os.homedir()
  const dirs = []
  if (process.platform === 'win32') {
    if (process.env.WINDIR) dirs.push(path.join(process.env.WINDIR, 'Fonts'))
    if (process.env.LOCALAPPDATA) dirs.push(path.join(process.env.LOCALAPPDATA, 'Microsoft', 'Windows', 'Fonts'))
  } else if (process.platform === 'darwin') {
    dirs.push('/System/Library/Fonts', '/System/Library/Fonts/Supplemental', '/Library/Fonts', path.join(home, 'Library', 'Fonts'))
  } else {
    dirs.push('/usr/share/fonts', '/usr/local/share/fonts', '/usr/share/fonts/truetype', path.join(home, '.fonts'), path.join(home, '.local', 'share', 'fonts'))
  }
  if (process.env.FTM_FONT_DIR) dirs.unshift(...process.env.FTM_FONT_DIR.split(path.delimiter).filter(Boolean))
  return dirs.filter(d => { try { return fs.statSync(d).isDirectory() } catch { return false } })
}

let fontIndex = null
function scanFonts() {
  if (fontIndex) return fontIndex
  const files = []
  const walk = (dir, depth) => {
    if (depth > 4) return
    let ents
    try { ents = fs.readdirSync(dir, {withFileTypes: true}) } catch { return }
    for (const e of ents.sort((a, b) => a.name.localeCompare(b.name))) {
      const full = path.join(dir, e.name)
      if (e.isDirectory()) walk(full, depth + 1)
      else if (/\.(ttf|otf)$/i.test(e.name)) files.push(full)
    }
  }
  for (const d of fontDirs()) walk(d, 0)
  fontIndex = files
  return files
}

function resolveFont(ref) {
  if (typeof ref !== 'string' || !ref.trim()) throw Error('Font must be a TTF/OTF path or a font name: '+ref)
  if (fs.existsSync(ref)) return path.resolve(ref)
  if (/[\\/]/.test(ref) || /\.(ttf|otf|ttc)$/i.test(ref)) throw Error('Font file not found: '+ref)
  const want = normFont(ref)
  const aliases = FONT_ALIASES[want] || [want]
  const suffix = /^(regular|roman|medium|normal|book|mt|psmt)?$/
  let best = null, bestScore = -1
  for (const f of scanFonts()) {
    const base = normFont(path.basename(f).replace(/\.(ttf|otf)$/i, ''))
    aliases.forEach((al, i) => {
      const a = normFont(al)
      let s = -1
      if (base === a) s = 1000 - i
      else if (base.startsWith(a) && suffix.test(base.slice(a.length))) s = 500 - i
      if (s > bestScore) { bestScore = s; best = f }
    })
  }
  if (bestScore < 0) throw Error('Font "'+ref+'" not found. Pass a TTF/OTF path or set FTM_FONT_DIR. Searched: '+fontDirs().join(path.delimiter))
  return best
}

function plan(layout) {
  const {width, height, bodyPt, placedWidthPt, labels} = layout
  const factor = positive(width) / positive(placedWidthPt)
  positive(height)
  positive(bodyPt)
  if (!Array.isArray(labels) || !labels.length) throw Error('Missing labels')
  const roles = {body:1, compact:0.9, heading:1.16, title:1.35, ...layout.roles}
  return labels.map(l => {
    const pt = positive(l.pt ?? (bodyPt * roles[l.role || 'body']))
    return {...l, pt, size:pt * factor}
  })
}

function measure(pdf,page) {
  if (!Number.isInteger(page) || page<1) throw Error('Specify page number')
  const p=String(page)
  const rows=runTool('pdfimages','FTM_PDFIMAGES',['-f',p,'-l',p,'-list',path.resolve(String(pdf))])
  return rows.trim().split(/\r?\n/).slice(2).map(row=>row.trim().split(/\s+/))
    .filter(r=>r[2]==='image' && r.length>=10).map(r=>({
      index:+r[1],widthPx:+r[3],heightPx:+r[4],
      placedWidthPt:72*positive(+r[3])/positive(+r.at(-4)),
      placedHeightPt:72*positive(+r[4])/positive(+r.at(-3))
    }))
}

function cleanFamily(f) {
  let s = String(f || '').replace(/^[A-Z]{6}\+/, '')
  s = s.replace(/(PSMT|PS-BoldMT|PS-ItalicMT|PS-BoldItalicMT|PS-Bold|PS-Italic|MT|PS)$/i, '')
  s = s.replace(/([a-z])(?=[A-Z])/g, '$1 ')
  return s.replace(/\s+/g, ' ').trim()
}

// Body text size, page size and embedded images of one PDF page.
function probe(pdf,page) {
  if (!Number.isInteger(page) || page<1) throw Error('Specify page number')
  const p=String(page)
  const images = measure(pdf, page)
  let body=null, pageWidthPt=null, pageHeightPt=null, candidates=[], note=null
  try {
    const xml = runTool('pdftohtml','FTM_PDFTOHTML',['-xml','-i','-stdout','-zoom','1','-f',p,'-l',p,path.resolve(String(pdf))])
    const pg = xml.match(/<page\b[^>]*>/)
    if (pg) {
      const w = pg[0].match(/\bwidth="([\d.]+)"/), h = pg[0].match(/\bheight="([\d.]+)"/)
      if (w) pageWidthPt = +w[1]
      if (h) pageHeightPt = +h[1]
    }
    const fonts = new Map()
    for (const m of xml.matchAll(/<fontspec\b([^>]*)\/>/g)) {
      const id = (m[1].match(/\bid="([^"]+)"/) || [])[1]
      const size = +(m[1].match(/\bsize="([\d.]+)"/) || [])[1]
      const family = (m[1].match(/\bfamily="([^"]*)"/) || [])[1] || ''
      if (id != null && Number.isFinite(size)) fonts.set(id, {size, family, chars: 0, tops: []})
    }
    for (const m of xml.matchAll(/<text\b([^>]*)>([\s\S]*?)<\/text>/g)) {
      const f = fonts.get((m[1].match(/\bfont="([^"]+)"/) || [])[1])
      if (!f) continue
      const txt = m[2].replace(/<[^>]+>/g, '').replace(/&[a-z#0-9]+;/gi, ' ').replace(/\s+/g, '')
      f.chars += txt.length
      if (txt.length) {
        const top = +(m[1].match(/\btop="(-?[\d.]+)"/) || [])[1]
        if (Number.isFinite(top)) f.tops.push(top)
      }
    }
    candidates = [...fonts.values()].filter(f => f.chars > 0).sort((a, b) => b.chars - a.chars)
    const total = candidates.reduce((s, f) => s + f.chars, 0)
    if (candidates.length) {
      const top = candidates[0]
      const tops = [...new Set(top.tops.map(t => Math.round(t * 10) / 10))].sort((a, b) => a - b)
      const pitches = []
      for (let i = 1; i < tops.length; i++) {
        const d = tops[i] - tops[i - 1]
        if (d >= top.size * 0.8 && d <= top.size * 3.2) pitches.push(d)
      }
      let leadingPt = null
      if (pitches.length) {
        pitches.sort((a, b) => a - b)
        leadingPt = Math.round(pitches[Math.floor(pitches.length / 2)] * 10) / 10
      }
      body = {fontPt: top.size, family: cleanFamily(top.family), chars: top.chars,
        share: Math.round(top.chars / total * 100) / 100, ...(leadingPt != null ? {leadingPt} : {})}
      candidates = candidates.slice(0, 4).map(f => ({size: f.size, family: cleanFamily(f.family), chars: f.chars}))
    }
  } catch (e) { note = e.message }
  return {page, ...(pageWidthPt != null ? {pageWidthPt, pageHeightPt} : {}), body,
    ...(candidates.length ? {sizeCandidates: candidates} : {}), images, ...(note ? {note} : {})}
}

// Fit a layout template to the page: body size from the text layer, placed width from the image.
function fit(pdf, page, layoutPath, opts = {}) {
  const layout = JSON.parse(fs.readFileSync(layoutPath, 'utf8'))
  const info = probe(pdf, page)
  if (!info.images.length) throw Error('No embedded raster image on page '+page)
  let img
  if (opts.image != null) {
    const k = Number(opts.image)
    if (!Number.isInteger(k) || k < 1 || k > info.images.length) throw Error('Image index out of range: 1..'+info.images.length)
    img = info.images[k - 1]
  } else {
    img = info.images.slice().sort((a, b) => b.placedWidthPt * b.placedHeightPt - a.placedWidthPt * a.placedHeightPt)[0]
  }
  const rawBody = opts.body != null ? Number(opts.body) : info.body && info.body.fontPt
  if (!Number.isFinite(rawBody) || rawBody <= 0) {
    throw Error('Body text size not detected. Pass --body <pt> (read it from LaTeX, Word styles or the PDF font list).')
  }
  const bodyPt = positive(rawBody)
  const placedWidthPt = Math.round(img.placedWidthPt * 100) / 100
  const warnings = []
  const arImg = img.placedWidthPt / img.placedHeightPt
  const arLayout = layout.width / layout.height
  if (Math.abs(arImg - arLayout) / arLayout > 0.02) {
    warnings.push('Layout aspect '+arLayout.toFixed(3)+' differs from the placed image '+arImg.toFixed(3)+'; render would refuse it. Adjust width and height of the template.')
  }
  if (!opts.body && info.body && info.body.share < 0.3) {
    warnings.push('Dominant text size covers only '+Math.round(info.body.share*100)+'% of characters; confirm bodyPt='+bodyPt+' against the manuscript.')
  }
  const resolved = {...layout, bodyPt, placedWidthPt}
  const labels = plan(resolved)
  if (opts.out) fs.writeFileSync(opts.out, JSON.stringify(resolved, null, 2) + '\n')
  return {pdf: path.basename(String(pdf)), page,
    image: {index: img.index, widthPx: img.widthPx, heightPx: img.heightPx,
      placedWidthPt: img.placedWidthPt, placedHeightPt: img.placedHeightPt},
    body: info.body, bodyPt, placedWidthPt,
    ...(info.pageWidthPt != null ? {pageWidthPt: info.pageWidthPt, pageHeightPt: info.pageHeightPt} : {}),
    warnings, labels, ...(opts.out ? {written: opts.out} : {})}
}

async function render(layout, input, output) {
  const sharp=require('sharp'), ot=require('opentype.js')
  const {width,height}=layout
  if(!Array.isArray(layout.fonts)||!layout.fonts.length) throw Error('Missing fonts')
  const m=await sharp(input).metadata()
  if(m.format!=='png'||m.depth!=='uchar'||m.space!=='srgb'||m.hasProfile||
     (m.pages||1)>1||(m.orientation||1)!==1||m.width*height!==m.height*width)
    throw Error('Expected matching static 8-bit sRGB PNG without ICC or rotation')
  const fonts=new Map()
  const boxes=[]
  const svg=plan(layout).map(l=>{
    const {x,y,size,text,color='#152339',font=0}=l
    if(!Number.isFinite(x)||!Number.isFinite(y)||!text.trim()||!/^#[a-f0-9]{6}$/i.test(color))
      throw Error('Bad label: '+text)
    if(!fonts.has(font)) fonts.set(font,ot.loadSync(resolveFont(layout.fonts[font])))
    const f=fonts.get(font)
    for(const ch of text) if(!f.charToGlyphIndex(ch)) throw Error('Missing glyph: '+ch)
    const len=f.getAdvanceWidth(text,size)
    if(len>positive(l.width)) throw Error('Reflow label: '+text+' needs '+Math.ceil(len)+' units')
    const glyph=f.getPath(text,l.left?x:x-len/2,y,size)
    const b=glyph.getBoundingBox()
    if(b.x1<0||b.y1<0||b.x2>width||b.y2>height) throw Error('Clipped label: '+text)
    for(const a of boxes) if(b.x1<a.x2&&a.x1<b.x2&&b.y1<a.y2&&a.y1<b.y2)
      throw Error('Overlapping labels: '+text+' / '+a.text)
    boxes.push({...b,text})
    return '<g fill="'+color+'">'+glyph.toSVG(4)+'</g>'
  }).join('')
  const overlay=Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+m.width+'" height="'+m.height+'" viewBox="0 0 '+width+' '+height+'">'+svg+'</svg>')
  const png=await sharp(input).composite([{input:overlay}]).png({compressionLevel:9,adaptiveFiltering:true}).toBuffer()
  fs.writeFileSync(output,png,{flag:'wx'})
  return {output,width:m.width,height:m.height,labels:boxes.length}
}

const USAGE='measure PDF PAGE | probe PDF PAGE | fit PDF PAGE LAYOUT [--image N] [--body PT] [--out FILE] | plan JSON | render JSON CLEAN.png NEW.png'

async function main(argv) {
  const [mode,...rest]=argv
  const flags={}, pos=[]
  for(let i=0;i<rest.length;i++){
    const a=rest[i]
    if(a==='--image'||a==='--body'||a==='--out'){
      if(rest[i+1]===undefined) throw Error('Missing value for '+a)
      flags[a.slice(2)]=rest[++i]
    } else pos.push(a)
  }
  if(mode==='measure') return measure(pos[0],Number(pos[1]))
  if(mode==='probe') return probe(pos[0],Number(pos[1]))
  if(mode==='fit'){
    if(!pos[2]) throw Error('fit PDF PAGE LAYOUT')
    return fit(pos[0],Number(pos[1]),pos[2],flags)
  }
  if(!['plan','render'].includes(mode)) throw Error(USAGE)
  const layout=JSON.parse(fs.readFileSync(pos[0],'utf8'))
  if(mode==='plan') return plan(layout)
  if(!pos[2]?.endsWith('.png')) throw Error('Specify a new .png output path')
  return render(layout,pos[1],pos[2])
}
module.exports={plan,render,measure,probe,fit,resolveFont}
if(require.main===module) main(process.argv.slice(2)).then(x=>console.log(JSON.stringify(x,null,2))).catch(e=>{
  console.error(e.message)
  process.exitCode=1
})
