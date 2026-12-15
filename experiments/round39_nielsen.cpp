// Round39 restricted ordered four-point Hurwitz computation for PGL2(23).
// Projective matrices, exact finite arithmetic, no subgroup tables.
#include <bits/stdc++.h>
using namespace std;
int p=23,n; using M=array<int,4>; using T=array<int,4>;
vector<M> G;vector<int> lookup,invs,orders,signs;vector<vector<int>> cls;vector<int> cid,imod;
int md(int x){x%=p;return x<0?x+p:x;}
int code(M a){return ((a[0]*p+a[1])*p+a[2])*p+a[3];}
M norm(M a){int k=0;while(!a[k])k++;int u=imod[a[k]];for(int&i:a)i=i*u%p;return a;}
int id(M a){return lookup[code(norm(a))];}
int mul(int i,int j){auto a=G[i],b=G[j];return id({(a[0]*b[0]+a[1]*b[2])%p,(a[0]*b[1]+a[1]*b[3])%p,(a[2]*b[0]+a[3]*b[2])%p,(a[2]*b[1]+a[3]*b[3])%p});}
int cj(int h,int g){return mul(mul(h,g),invs[h]);}
int one;
int power(int g,int k){int r=one;while(k){if(k&1)r=mul(r,g);g=mul(g,g);k>>=1;}return r;}
int gen(T a){vector<char> seen(n);vector<int> q{one};seen[one]=1;for(size_t i=0;i<q.size();i++)for(int g:a){int y=mul(q[i],g);if(!seen[y]){seen[y]=1;q.push_back(y);}}return q.size();}
T braid(T a,int i){int x=a[i],y=a[i+1];a[i]=cj(x,y);a[i+1]=x;return a;}
map<pair<int,int>,pair<int,int>> expected={
 {{2,2},{0,0}},{{2,3},{132,34}},{{2,4},{132,35}},{{2,6},{132,34}},{{2,23},{138,32}},
 {{3,3},{264,80}},{{3,4},{264,85}},{{3,6},{264,91}},{{3,23},{276,85}},
 {{4,4},{264,84}},{{4,6},{264,85}},{{4,23},{276,86}},{{6,6},{264,80}},{{6,23},{276,85}},{{23,23},{276,78}}};
void compute(int A,int B,int C,int D){
 int a=cls[A][0];vector<int> cent,trans(n,-1);
 for(int h=0;h<n;h++){int z=cj(h,a);trans[z]=invs[h];if(z==a)cent.push_back(h);}
 auto canon=[&](T t){int h=trans[t[0]];assert(h>=0);for(int&i:t)i=cj(h,i);T best=t;for(int k:cent){T u=t;for(int&i:u)i=cj(k,i);best=min(best,u);}return best;};
 set<T> reps;int raw=0;
 for(int b:cls[B])for(int c:cls[C]){int d=invs[mul(mul(a,b),c)];if(cid[d]!=D)continue;raw++;reps.insert(canon({a,b,c,d}));}
 vector<T> good;for(auto t:reps)if(gen(t)==n)good.push_back(t);
 map<T,int> ix;for(int i=0;i<(int)good.size();i++)ix[good[i]]=i;
 int m=good.size();vector<int> P(m),Q(m),R(m);
 for(int i=0;i<m;i++){P[i]=ix.at(canon(braid(braid(good[i],0),0)));Q[i]=ix.at(canon(braid(braid(good[i],1),1)));}
 assert(set<int>(P.begin(),P.end()).size()==good.size()&&set<int>(Q.begin(),Q.end()).size()==good.size());
 for(int i=0;i<m;i++)R[i]=P[Q[i]];
 vector<char> used(m);int norb=0,lastg=0;int c=orders[cls[C][0]],d=orders[cls[D][0]];
 cout<<"orders 2,2,"<<c<<","<<d<<" raw="<<raw<<" inner="<<reps.size()<<" gen="<<m<<" orbits:";
 for(int i=0;i<m;i++){if(used[i])continue;norb++;vector<int> orb{i};used[i]=1;for(size_t j=0;j<orb.size();j++)for(int k:{P[orb[j]],Q[orb[j]]})if(!used[k]){used[k]=1;orb.push_back(k);}
 int cy=0;vector<map<int,int>> part;for(auto*v:{&P,&Q,&R}){map<int,int> counts;set<int> rem(orb.begin(),orb.end());while(!rem.empty()){int j=*rem.begin(),u=j,k=0;do{assert(rem.erase(u)==1);u=(*v)[u];k++;}while(u!=j);cy++;counts[k]++;}part.push_back(counts);}
 assert(((int)orb.size()-cy)%2==0);int genus=1+((int)orb.size()-cy)/2;lastg=genus;
 cout<<" ["<<orb.size()<<",g="<<genus<<";";for(auto v:part){for(auto[k,c0]:v)cout<<k<<"^"<<c0<<",";cout<<";";}cout<<"]";}
 cout<<endl;
 assert(norb==(m?1:0));assert(expected.at(minmax(c,d))==make_pair(m,lastg));
}
int main(){
 imod.resize(p);for(int i=1;i<p;i++)for(int j=1;j<p;j++)if(i*j%p==1)imod[i]=j;
 lookup.assign(p*p*p*p,-1);set<int> squares;for(int i=1;i<p;i++)squares.insert(i*i%p);
 for(int a=0;a<p;a++)for(int b=0;b<p;b++)for(int c=0;c<p;c++)for(int d=0;d<p;d++){M x={a,b,c,d};int det=md(a*d-b*c);if(!det)continue;int k=0;while(!x[k])k++;if(x[k]!=1)continue;lookup[code(x)]=G.size();G.push_back(x);signs.push_back(!squares.count(det));}
 n=G.size();assert(n==12144);one=id({1,0,0,1});invs.resize(n);orders.resize(n);cid.assign(n,-1);
 for(int i=0;i<n;i++){auto a=G[i];invs[i]=id({a[3],md(-a[1]),md(-a[2]),a[0]});int t=i,k=1;while(t!=one){t=mul(t,i);k++;}orders[i]=k;}
 for(int i=0;i<n;i++)if(cid[i]<0){set<int> c;for(int h=0;h<n;h++)c.insert(cj(h,i));int j=cls.size();cls.emplace_back(c.begin(),c.end());for(int t:c)cid[t]=j;}
 vector<int> inner;int out=-1;set<int> inorders;
 for(int j=0;j<(int)cls.size();j++){int a=cls[j][0],o=orders[a],s=signs[a];bool rat=true;for(int k=1;k<o;k++)if(gcd(k,o)==1&&cid[power(a,k)]!=j)rat=false;
 cout<<j<<" order="<<o<<" outer="<<s<<" size="<<cls[j].size()<<" rational="<<rat<<endl;
 if(rat&&s){assert(o==2&&out<0&&cls[j].size()==276);out=j;}if(rat&&!s&&o>1){inner.push_back(j);inorders.insert(o);}}
 assert(out>=0&&inner.size()==5&&(inorders==set<int>{2,3,4,6,23}));
 for(int i=0;i<(int)inner.size();i++)for(int j=i;j<(int)inner.size();j++)compute(out,out,inner[i],inner[j]);
 cout<<"All 15 rational-class two-outer-involution multisets verified."<<endl;
}
