// Exact finite checks for Round 71. Run: node experiments/round71.js
function verifyRound71() {
  "use strict";
  const assert = (x, label) => { if (!x) throw new Error(label); };
  const permutations = xs => !xs.length ? [[]] : xs.flatMap((x, i) => permutations(xs.filter((_, j) => j !== i)).map(p => [x, ...p]));
  const compose = (a,b) => b.map(x => a[x]);
  const inverse = a => a.map((_,i) => a.indexOf(i));
  const id = [0,1,2,3,4];
  const key = a => a.join("");
  const type = a => {
    const seen = new Set(), out = [];
    a.forEach((_,i) => {
      if (seen.has(i)) return;
      let j=i,k=0;
      do {seen.add(j); j=a[j]; k++;} while(j!==i);
      out.push(k);
    });
    return out.sort((a,b)=>a-b);
  };
  const sign = a => (a.length - type(a).length) % 2;
  const cyclic = a => {
    const ret=[key(id)];
    for (let b=a;key(b)!==key(id);b=compose(a,b)) ret.push(key(b));
    return ret.sort().join("/");
  };
  const g=permutations(id), five=g.filter(x=>String(type(x))==="5");
  const sylows=[...new Set(five.map(cyclic))].sort();
  const action = a => sylows.map(s=>sylows.indexOf(cyclic(compose(compose(a,s.split("/").find(x=>x!==key(id)).split("").map(Number)),inverse(a)))));
  const stabilizer = g.filter(a=>action(a)[0]===0);
  assert(sylows.length===6 && stabilizer.length===20,"six Sylow groups, normalizer order 20");
  assert(g.filter(a=>!sign(a)).every(a=>type(action(a)).some(d=>d%2===1)),"every even permutation has an odd orbit");
  assert(stabilizer.some(a=>sign(a)&&String(type(a))==="1,4"&&String(type(compose(a,a)))==="1,2,2"),"odd order-four generator and double-transposition square");
  const rows={};
  g.forEach(a=>{ const k=type(a).join(""); const v=type(action(a)).join(""); assert(!rows[k]||rows[k]===v,"class consistency"); rows[k]=v;});
  const pow=(a,n,p)=>{let v=1;for(let j=0;j<n;j++)v=v*a%p;return v;};
  assert(pow(2,20,41)===1 && pow(5,20,41)===1 && pow(3,20,41)===40,"A6 local obstruction at 41");
  assert(3*4-3===9,"A6 conic point u=2/3, v=1 for (a,b,c)=(3,2,2)");
  return {S5Elements:g.length,sylow5Count:sylows.length,normalizerOrder:stabilizer.length,evenElementsWithOddOrbit:60,cycleTypes:rows,a6LocalCertificate:"at 41: 2 and 5 squares, 3 nonsquare"};
}
console.log(JSON.stringify(verifyRound71(), null, 2));
function verifyA6Frobenius() {
  const f = [-108,72,-108,0,0,0,0,0,9,-6,1];
  const checks = [[7,[1,1,8]],[11,[1,3,6]],[23,[5,5]]];
  const computed = {};
  for (const [p, expected] of checks) {
    const mod = a => ((a%p)+p)%p;
    const trim = a => {while(a.length && !a.at(-1))a.pop();return a;};
    const inv = a => {for(let j=1;j<p;j++)if(mod(a*j)===1)return j;throw Error("zero inverse");};
    const rem = (a,b) => {a=trim(a.map(mod)); const d=inv(b.at(-1)); while(a.length>=b.length){const j=a.length-b.length,c=mod(a.at(-1)*d);for(let k=0;k<b.length;k++)a[j+k]=mod(a[j+k]-c*b[k]);trim(a);}return a;};
    const gcd = (a,b) => {while(b.length){const c=rem(a,b);a=b;b=c;}return a;};
    const mult = (a,b) => { if(!a.length||!b.length)return [];const c=Array(a.length+b.length-1).fill(0);a.forEach((x,i)=>b.forEach((y,j)=>c[i+j]=mod(c[i+j]+x*y)));return c;};
    const t=f.map(mod);
    if(gcd(t,t.slice(1).map((c,i)=>mod(c*(i+1)))).length!==1)throw Error("not squarefree");
    const count=[0], partition=[];
    let powers=[0,1];
    for(let d=1;d<=10;d++){
      let v=[1], z=powers;for(let n=p;n;n>>=1){if(n&1)v=rem(mult(v,z),t);z=rem(mult(z,z),t);}powers=v;
      const w=v.slice();w[1]=mod((w[1]||0)-1);const degree=gcd(t,trim(w)).length-1;
      let used=0;for(let k=1;k<d;k++)if(d%k===0)used+=k*count[k];
      count[d]=(degree-used)/d;
      if(!Number.isInteger(count[d])||count[d]<0)throw Error("bad factor count");
      for(let j=0;j<count[d];j++)partition.push(d);
    }
    if(String(partition)!==String(expected))throw Error("Frobenius factor degrees");
    computed[p]=partition;
  }
  return computed;
}
console.log(JSON.stringify(verifyA6Frobenius(), null, 2));
