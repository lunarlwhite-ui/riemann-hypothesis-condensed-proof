const fs = require('node:fs');
const crypto = require('node:crypto');
const zlib = require('node:zlib');
const targets = ['selmerZ1.exists_split_primes_relations', 'IsPencil.length_le_of_unseen_class', 'Data.hasSum_inner_triLift', 'Data.exists_isTriangle', 'IsTriangle.weightedChain_descent', 'Data.integral_forms_long', 'Data.exists_family_covolumeSq_le','entireL_ne_zero_of_primeError_le'];
const components = [...new Set(targets.flatMap(n => n.split('.')))];
async function run() {
  const names = new Map([[0, '']]);
  const foundIds = new Map();
  const records = new Map();
  const hash = crypto.createHash('sha256');
  let carry = '', offset = 0;
  const compressed = fs.createReadStream(process.argv[2], { highWaterMark: 1024*1024 });
  for await (const chunk of compressed.pipe(zlib.createZstdDecompress({chunkSize:1024*1024}))) {
    hash.update(chunk);
    const data = carry + chunk.toString('latin1');
    const limit = data.lastIndexOf('\n')+1;
    const text = data.slice(0,limit);
    carry = data.slice(limit);
    function scan(needle, read) {
      let at = text.indexOf(needle);
      while (at !== -1) {
        const start = text.lastIndexOf('\n',at)+1;
        const end = text.indexOf('\n',at);
        read(text.slice(start,end),offset+start);
        at=text.indexOf(needle,at+needle.length);
      }
    }
    for(const part of components) scan('"str":"'+part+'"',(line)=>{
      const o=JSON.parse(line);
      if (!o.str || !names.has(o.str.pre)) return;
      const parent=names.get(o.str.pre);
      const full=parent?parent+'.'+part:part;
      if (!targets.some(n=>n===full || n.startsWith(full+'.'))) return;
      names.set(o.in,full);
      if (targets.includes(full)) foundIds.set(o.in,full);
    });
    for(const [id,full] of foundIds) scan('"name":'+id+',"type":',(line,pos)=>{
      if (!line.startsWith('{"thm":')) return;
      const o=JSON.parse(line).thm;
      if (o.name===id && Number.isInteger(o.value)) records.set(full,{name:full,offset:pos,nameID:id,typeID:o.type,valueID:o.value});
    });
    offset+=limit;
  }
  const digest=hash.digest('hex');
  if(offset!==5172274528 || digest!=='ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b'||carry)throw Error('Incorrect input');
  const output={bytes:offset,sha256:digest,records:[...records.values()],missing:targets.filter(n=>!records.has(n))};
  fs.writeFileSync(process.argv[3],JSON.stringify(output,null,2)+'\n');
  console.log('Located '+records.size+'/'+targets.length+' requested proved declarations; unmatched: '+output.missing.join(', '));
}
run().catch(e=>{console.error(e);process.exitCode=1;});
