// Optional elliptic-coordinate search; g++ -O3 -std=c++17 round33_elliptic_search.cpp -o esearch
#include <bits/stdc++.h>
using namespace std;using I=__int128_t;using ll=long long;
bool square(I x){if(x<=0)return false;I z=(I)sqrtl((long double)x);while(z*z>x)--z;while((z+1)*(z+1)<=x)++z;return z*z==x;}
int main(){bool qr[64]={};for(int i=0;i<64;i++)qr[i*i%64]=true;
 int fibers=0;for(ll l=1;l<=100;l++)for(ll j=-100;j<=100;j++){
 if(!j||abs(j)==l||gcd(abs(j),l)!=1)continue;
 ll qm=5*j*j-4*j*l+l*l,qp=5*j*j+4*j*l+l*l;
 if(5*qp%41||!square(5*qp/41))continue;fibers++;
 ll D=qp*(j-l)*(j-l)*(j-l)*(j-l),M=qm*(j+l)*(j+l)*(j+l)*(j+l);
 for(int a:{3,123})for(ll h=1;h<=2000;h++)for(ll k=1;k<=2000;k++){
 if(h==k)continue;I R=(I)D*h-(I)M*k;if(!R||(R>0)!=(h>k))continue;
 I X=(I)a*qm*h*(h-k)*k*R;if(!qr[(unsigned long long)X&63]||gcd(h,k)!=1)continue;
 if(square(X)){cout<<"point s "<<j<<"/"<<l<<" A "<<a<<" w "<<h<<"/"<<k<<endl;return 0;}}
 }cout<<"fibers "<<fibers<<"; no non-2-torsion affine point in stated coordinate box."<<endl;
}
