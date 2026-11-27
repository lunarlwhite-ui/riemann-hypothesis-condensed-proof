const fs = require("node:fs");
const crypto = require("node:crypto");
const zlib = require("node:zlib");
const names = ["Data", "twoSidedSubst_stackedDetProd", "twoSidedSubst_firstColsCoord", "lineMultiplier_integral_and_small"];
const input = process.argv[2];
async function main() {
 const hash = crypto.createHash("sha256");
 const stream = fs.createReadStream(input,{highWaterMark: 1048576}).pipe(zlib.createZstdDecompress({chunkSize:1048576}));
 let offset = 0, carry = "";
 const ids = new Map(), records = [];
 // Latin-1 decoding preserves the byte index for this ASCII-only search.
 for await (const chunk of stream) {
  hash.update(chunk);
  let text = carry + chunk.toString("latin1");
  const end = text.lastIndexOf("\n") + 1;
  carry = text.slice(end); text = text.slice(0,end);
  function findLines(needle, accept) {
   let p = text.indexOf(needle);
   while (p >= 0) {
    const lo = text.lastIndexOf("\n",p) + 1, hi = text.indexOf("\n",p);
    accept(text.slice(lo,hi), offset + lo);
    p = text.indexOf(needle,p+needle.length);
   }
  }
  for (const name of names) {
   findLines('"str":"'+name+'"',(line,at) => {
    const item = JSON.parse(line);
    if (!item.str) return;
    const expectedParent = name === "lineMultiplier_integral_and_small" ? ids.get("Data")?.id : 0;
    if (item.str.pre === expectedParent) ids.set(name,{id:item.in, parent:item.str.pre, byteOffset:at});
   });
  }
  for (const [name, info] of ids) {
   if (name === "Data") continue;
   findLines('"name":'+info.id+',"type":',(line,at) => {
    if (!line.startsWith('{"thm":')) return;
    const item = JSON.parse(line).thm;
    if (item.name !== info.id || !Number.isInteger(item.value)) return;
    const fullName = name === "lineMultiplier_integral_and_small" ? "Data."+name : name;
    records.push({fullName,byteOffset:at,rawRecord:line,name:item.name,type:item.type,value:item.value});
   });
  }
  offset += end;
 }
 const sha256 = hash.digest("hex");
 if (offset !== 5172274528 || sha256 !== "ab7b4223b9bd748a1aa68bdb63afb6d6264121fc834aadba7ba3d3796c32115b" || carry || records.length !== 3 || new Set(records.map(r=>r.fullName)).size !== 3) throw new Error("export fingerprint or theorem record mismatch");
 console.log(JSON.stringify({uncompressedBytes:offset,sha256,offsetBasis:"zero-based byte offsets at the first byte of each record",names:Object.fromEntries(ids),records},null,2));
}
main().catch(e => {console.error(e.message);process.exitCode=1;});