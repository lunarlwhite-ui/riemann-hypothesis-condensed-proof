const fs = require('node:fs');
const zlib = require('node:zlib');
const crypto = require('node:crypto');
async function main() {
  const [input, output] = process.argv.slice(2);
  const names=[null], hash=crypto.createHash('sha256');
  const fd=fs.openSync(output,'w');
  const fullName=id=>{let p=id; const parts=[];while(p){const node=names[p];if(!node)throw Error('missing name '+p);parts.push(node[1]);p=node[0];}return parts.reverse().join('.');};
  let total=0,tail='',count=0;
  fs.writeSync(fd,'declaration\toffset\tname_id\ttype_id\tvalue_id\n');
  try {
    for await(const chunk of fs.createReadStream(input,{highWaterMark:1<<20}).pipe(zlib.createZstdDecompress({chunkSize:1<<20}))){
      hash.update(chunk);const data=tail+chunk.toString('latin1');const limit=data.lastIndexOf('\n')+1;tail=data.slice(limit);
      const chunkLines=data.slice(0,limit);const out=[];
      for(const m of chunkLines.matchAll(/^(?:\{"in":\d+,|\{"thm":)[^\n]+/gm)){
        const line=Buffer.from(m[0],'latin1').toString('utf8');const rec=JSON.parse(line);
        if(rec.in!==undefined){const bit=rec.str||rec.num;names[rec.in]=[bit.pre,String(bit.str??bit.i)];}
        else{const t=rec.thm;if(Number.isInteger(t.value)){out.push([fullName(t.name),total+m.index,t.name,t.type,t.value].join('\t'));count++;}}
      }
      if(out.length)fs.writeSync(fd,out.join('\n')+'\n');total+=limit;
    }
    const digest=hash.digest('hex');
    if(tail||total!==5172274528||digest!=='ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b')throw Error('export hash/size mismatch');
    console.log(count+' proved declarations indexed, full input '+digest);
  } finally {fs.closeSync(fd);}
}
main().catch(e=>{console.error(e);process.exitCode=1;});
