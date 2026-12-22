const test=require('node:test')
const assert=require('node:assert/strict')
const fs=require('node:fs'), path=require('node:path'), os=require('node:os')
const {plan,render,probe,fit,resolveFont}=require('../scripts/type.cjs')
const example=require('../examples/layout.json')
const LAYOUT=path.join(__dirname,'..','examples','layout.json')
const FIXTURE=path.join(__dirname,'fixtures','body-figure.pdf')

function latinFont(){
  try { return process.env.TEST_FONT || resolveFont(example.fonts[0]) } catch { return null }
}

test('halving placement width doubles source size for the same printed type',()=>{
  assert.equal(plan(example)[1].size,50)
  assert.equal(plan({...example,placedWidthPt:120})[1].size,100)
  assert.throws(()=>plan({...example,placedWidthPt:0}))
})

test('font names resolve across platforms; explicit paths and unknown names behave',()=>{
  const font=latinFont()
  if(!font) return // no Times-like font on this machine
  assert.ok(fs.existsSync(font))
  assert.equal(resolveFont(font),path.resolve(font))
  assert.equal(resolveFont(path.resolve(font)),path.resolve(font))
  assert.throws(()=>resolveFont('definitely-not-a-font-xyz'),/not found/)
  assert.throws(()=>resolveFont('/no/such/font.ttf'),/not found/)
})

test('render, bounds, overlap and overwrite protection',async t=>{
  const sharp=require('sharp')
  const font=latinFont()
  if(!font) return t.skip('Provide TEST_FONT pointing to a Latin TTF')
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'type-match-'))
  t.after(()=>fs.rmSync(dir,{recursive:true,force:true}))
  const src=path.join(dir,'clean.png'),dst=path.join(dir,'out.png')
  const layout=process.env.TEST_FONT?{...example,fonts:[font]}:{...example}
  await sharp({create:{width:2400,height:1200,channels:3,background:'white'}}).png().toFile(src)
  await render(layout,src,dst)
  assert.equal((await sharp(dst).metadata()).width,2400)
  assert.ok((await sharp(dst).stats()).channels[0].min<100)
  await assert.rejects(render(layout,src,dst),/EEXIST/)
  const l=layout.labels[1]
  for(const [labels,error] of [[[l,l],/Overlapping/],[[{...l,x:0}],/Clipped/],[[{...l,width:1}],/Reflow/]])
    await assert.rejects(render({...layout,labels},src,dst),error)
})

test('probe reads body size and page size on a non-standard page; fit plans from them',t=>{
  if(!fs.existsSync(FIXTURE)) return t.skip('fixture missing')
  let info
  try { info=probe(FIXTURE,1) } catch(e){ return t.skip('Poppler not available: '+e.message) }
  if(!info.body) return t.skip('pdftohtml not available: '+info.note)
  assert.equal(info.pageWidthPt,460)
  assert.equal(info.pageHeightPt,640)
  assert.equal(info.body.fontPt,10)
  assert.equal(info.body.leadingPt,12)
  assert.match(info.body.family,/Times/)
  assert.equal(info.images.length,1)
  assert.ok(Math.abs(info.images[0].placedWidthPt-240)<0.01)
  assert.ok(Math.abs(info.images[0].placedHeightPt-120)<0.01)

  const dir=fs.mkdtempSync(path.join(os.tmpdir(),'type-fit-'))
  t.after(()=>fs.rmSync(dir,{recursive:true,force:true}))
  const out=path.join(dir,'resolved.json')
  const res=fit(FIXTURE,1,LAYOUT,{out})
  assert.equal(res.bodyPt,10)
  assert.equal(res.placedWidthPt,240)
  assert.deepEqual(res.labels.map(l=>l.size),[58,50,50])
  assert.deepEqual(res.warnings,[])
  const layout=JSON.parse(fs.readFileSync(out,'utf8'))
  assert.equal(layout.bodyPt,10)
  assert.equal(layout.placedWidthPt,240)

  const forced=fit(FIXTURE,1,LAYOUT,{body:'12'})
  assert.equal(forced.bodyPt,12)
  assert.equal(forced.labels[1].size,60)
  assert.throws(()=>fit(FIXTURE,1,LAYOUT,{image:'2'}),/range/)

  const tall=path.join(dir,'tall.json')
  fs.writeFileSync(tall,JSON.stringify({...JSON.parse(fs.readFileSync(LAYOUT,'utf8')),width:1000}))
  assert.equal(fit(FIXTURE,1,tall,{}).warnings.length,1)
})
