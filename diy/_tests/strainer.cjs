// Run with node diy/_tests/strainer.cjs
const {readFileSync} = require('node:fs');
const {join} = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const file = process.argv[2] || join(__dirname, '..', 'index.html');
const page = readFileSync(file, 'utf8');
const script = page.split('<script id="app-script">')[1].split('</script>')[0];
const core = script.split(/bindEvents\(\);\s*syncState\(\);\s*render\(\);/);
assert.equal(core.length, 2);
const context = {window:{}};
const cfg=page.split('<script id="cp-partners-config">')[1].split('</script>')[0];
vm.runInNewContext(cfg,context,{timeout:1000});
vm.runInNewContext(core.join('\nwindow.renderForTest = renderResultHtml;\n'),context,{timeout:1000,contextCodeGeneration:{strings:false,wasm:false}});
const {FaucetApp, DrainCore} = context.window;
const evaluate = overrides => DrainCore.evaluateStrainer({...FaucetApp.state.drain, ...overrides});
const cases = [
  [{},'ok',null,false],
  [{oldRimOuterMm:150},'ok',0,false],
  [{oldRimOuterMm:148.1},'ok',1.9,false],
  [{oldRimOuterMm:148},'check',2,true],
  [{oldRimOuterMm:147},'check',3,true],
  [{oldRimOuterMm:143,rimOuterMm:145,holeInnerMm:140,basketOuterMm:138},'check',2,true],
  [{unit:'cm',oldRimOuterMm:14.8,rimOuterMm:15,holeInnerMm:14.5,basketOuterMm:13.8,basketDepthMm:5},'check',2,true],
  [{holeInnerMm:150},'no',null,false],
  [{basketOuterMm:144},'ok',null,false],
  [{basketOuterMm:144.1},'no',null,false],
  [{holeInnerMm:148},'check',null,false],
  [{holeInnerMm:'',rimOuterMm:140},'check',null,false],
  [{drainStructure:'dropin_small',rimOuterMm:110,basketOuterMm:90,holeInnerMm:''},'check',null,false],
  [{needCover:true},'check',null,false],
  [{needCover:true,oldRimOuterMm:150},'parts',0,false],
  [{oldRimOuterMm:145},'check',null,false],
  [{oldRimOuterMm:-1},'check',null,false],
  [{oldRimOuterMm:5},'check',null,false],
  [{oldRimOuterMm:14.8},'check',null,false],
  [{oldRimOuterMm:20},'check',null,false],
  [{unit:'cm',oldRimOuterMm:148,rimOuterMm:15,holeInnerMm:14.5,basketOuterMm:13.8,basketDepthMm:5},'check',null,false],
  [{unit:'cm',oldRimOuterMm:15,rimOuterMm:15,holeInnerMm:14.5,basketOuterMm:13.8,basketDepthMm:5},'ok',0,false],
  [{fixType:'unknown'},'check',null,false],
  [{fixType:'lock'},'check',null,false],
  [{drainStructure:'seamless'},'check',null,false],
  [{rimOuterMm:15,oldRimOuterMm:14.8},'check',null,false]
];
for (const [input,verdict,delta,lift] of cases) {
  const r=evaluate(input);
  assert.deepEqual([r.verdict,r.detail.rimDelta,r.detail.rimLift],[verdict,delta,lift],JSON.stringify(input));
  if(verdict==='check'|| verdict==='no') assert(!r.parts.some(p=>p.status==='need'));
}
assert(evaluate({}).warnings.some(w=>w.text.includes('보류')));
assert(!evaluate({}).warnings.some(w=>w.level==='warn' && w.text.includes('들뜰')));
console.log('PASS',cases.length,'drain cases');

assert(evaluate({oldRimOuterMm:14.8}).warnings.some(w=>w.text.includes('148mm로 입력')));
const config=context.window.CP_CONFIG;
const keys=Object.keys(config.links);
for (const key of keys) {
  const link=FaucetApp.cpLink(key);
  if(!link.sponsored && config.enabled!==false) {
    const u=new URL(link.url);
    assert.equal(u.origin+u.pathname,'https://www.coupang.com/np/search');
    assert.equal(u.searchParams.get('q'),config.queries[key]||key);
  }
}
const {renderForTest}=context.window;
Object.assign(config,{enabled:true,links:{},searchUrlTemplate:''});
const dummy='https://example.invalid/affiliate-test';
config.links.strainer_perforated=dummy;
const result=renderForTest(evaluate({}),'dr-');
const start=result.indexOf('class="buy-wrap"');
const row=result.slice(start,result.indexOf('</li>',start));
assert(row.includes('data-sponsored="1"')&&row.includes('sponsored nofollow noopener'));
assert(row.indexOf('수수료')>=0 && row.indexOf('수수료')<row.indexOf(dummy));
assert(result.includes('data-sponsored="0"')&&result.includes('일반 검색'));
const {FaucetCore,MohairCore}=context.window;
const trap=overrides=>FaucetCore.evaluateTrap({...FaucetApp.state.trap,...overrides});
const mohair=overrides=>MohairCore.evaluateMohair({...FaucetApp.state.mohair,...overrides});
for (const [normal,changed,key,expected] of [
  [evaluate({}),evaluate({rimOuterMm:162}),'strainer_perforated','162mm'],
  [trap({}),trap({direction:'floor'}),'pvc_trap_50','S트랩'],
  [trap({}),trap({outerMm:89}),'pvc_cleanout','75A'],
  [mohair({}),mohair({hasFin:'fin'}),'mohair_slot','핀']
]) {
  config.links[key]=dummy;
  const lookup=r=>FaucetApp.cpLink(key,r.parts.find(p=>p.id===key).q);
  const fixed=lookup(normal);
  assert.equal(fixed.url,dummy,fixed.query);
  const alt=lookup(changed);
  assert(!alt.sponsored && alt.query.includes(expected),key);
  assert.equal(new URL(alt.url).searchParams.get('q'),alt.query);
}
console.log('PASS 4 size and type changes with fixed affiliate links');
config.links={};
const plain=renderForTest(evaluate({}),'dr-');
assert(!plain.includes('수수료')&&!plain.includes('data-sponsored="1"'));
config.enabled=false;
assert.equal(FaucetApp.cpLink('strainer_perforated').url,null);
console.log('PASS',keys.length,'link keys, mixed links, plain links, and disabled links');
