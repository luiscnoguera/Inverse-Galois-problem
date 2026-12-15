// Optional bounded exact search; g++ -O3 -std=c++17 round33_search.cpp -o search
// Run ./search . No solution within the documented finite box is not a proof of impossibility.
#include <bits/stdc++.h>
using namespace std; using I=__int128_t; using ll=long long;
bool square(I x){if(x<=0)return false; I z=(I)sqrtl((long double)x);
 while(z*z>x)--z;while((z+1)*(z+1)<=x)++z;return z*z==x;}
int main(){
 const int H=80,J=150; const int lab[]={3,41,123};
 bool qr[64]={};for(int i=0;i<64;i++)qr[i*i%64]=true;
 for(int a:lab){vector<pair<ll,ll>> us;
 for(int n=1;n<=J;n++)for(int m=1;m<=J;m++)if(gcd(m,n)==1&&n*n-a*m*m)us.push_back({n*n-a*m*m,n*n});
 for(ll l=1;l<=H;l++)for(ll j=-H;j<=H;j++){
 if(!j||abs(j)==l||gcd(abs(j),l)!=1)continue;
 ll qm=5*j*j-4*j*l+l*l,qp=5*j*j+4*j*l+l*l,d=j-l;
 ll D=d*d*d*d*qp,N=-32*j*j*j*j*j*l;
 for(auto [P,V]:us){I R=(I)D*P-(I)N*V;if(!R||(R>0)!=(P>0))continue;
 I X=(I)qm*qp*P*R;
 for(int b:lab)if(b!=a&&X%(5*b)==0){I Y=X/(5*b);
 if(qr[(unsigned long long)Y&63]&&square(Y)){cout<<"solution squareclasses "<<a<<" "<<b<<" s "<<j<<"/"<<l<<endl;return 0;}}}}
 cerr<<"completed A="<<a<<endl;}
 cout<<"No nonbranch point in stated box."<<endl;
}
