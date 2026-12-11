#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <omp.h>

// Monomial order: 1, x, y, x^2, xy, y^2. All coefficients lie in [-2,2].
constexpr int N = 15625;
using Coeff = std::array<int,6>;

Coeff decode(int id) {
    Coeff c{};
    for (int j=0;j<6;++j) { c[j]=id%5-2; id/=5; }
    return c;
}
int encode(const Coeff& c) {
    int id=0, mul=1;
    for (int a:c) { id+=(a+2)*mul; mul*=5; }
    return id;
}
int canonical(int id) {
    Coeff c=decode(id); int answer=id;
    for(int sx:{-1,1}) for(int sy:{-1,1}) {
        answer=std::min(answer,encode({c[0],sx*c[1],sy*c[2],c[3],sx*sy*c[4],c[5]}));
        answer=std::min(answer,encode({c[0],sy*c[2],sx*c[1],c[5],sx*sy*c[4],c[3]}));
    }
    return answer;
}
int eval(const Coeff& c,int x,int y) {
    return c[0]+c[1]*x+c[2]*y+c[3]*x*x+c[4]*x*y+c[5]*y*y;
}
void write_u32(std::ostream& out,uint32_t x) {
    for(int j=0;j<4;++j) out.put(char((x>>(8*j))&255));
}

int main(int argc,char**argv) {
    const int M=argc>1?std::stoi(argv[1]):6;
    const std::string stem=argc>2?argv[2]:"tmp/continuation_pp4/n7";
    const int threads=argc>3?std::stoi(argv[3]):2;
    if(M<4 || M>64) return 2;
    omp_set_num_threads(threads);
    auto start=std::chrono::steady_clock::now();
    std::vector<Coeff> coeffs(N);
    std::vector<int> reps;
    for(int id=0;id<N;++id) {
        coeffs[id]=decode(id);
        if(canonical(id)==id) reps.push_back(id);
    }
    const int side=2*M+1, point_count=side*side;
    const int words=(point_count+63)/64;
    const size_t stride=size_t(M+1)*words;
    std::vector<uint64_t> full(size_t(N)*stride), bounded(size_t(N)*stride);
    #pragma omp parallel for schedule(static)
    for(int id=0;id<N;++id) {
        int point=0;
        for(int x=-M;x<=M;++x) for(int y=-M;y<=M;++y,++point) {
            int v=eval(coeffs[id],x,y);
            if(v>=1 && v<=M) {
                size_t at=size_t(id)*stride+size_t(v)*words+point/64;
                uint64_t bit=uint64_t(1)<<(point%64);
                full[at]|=bit;
                if(std::max(std::abs(x),std::abs(y))<=v) bounded[at]|=bit;
            }
        }
    }
    std::vector<std::array<int,4>> quadruples;
    for(int a=1;a<=M;++a) for(int b=a+1;b<=M;++b)
        for(int c=b+1;c<=M;++c) for(int d=c+1;d<=M;++d)
            quadruples.push_back({a,b,c,d});
    if(quadruples.size()>254) {
        std::cerr<<"Byte certificates require at most 254 quadruples.\n";return 2;
    }
    std::vector<unsigned char> certificate(size_t(reps.size())*N,255);
    std::vector<std::vector<uint32_t>> failures(reps.size());
    std::vector<std::vector<uint32_t>> hist(reps.size(),std::vector<uint32_t>(quadruples.size()+1));
    int completed=0;
    #pragma omp parallel for schedule(dynamic,4)
    for(int ri=0;ri<int(reps.size());++ri) {
        int p=reps[ri];
        for(int q=0;q<N;++q) {
            int cache[65][65];
            for(int a=1;a<=M;++a) for(int b=a+1;b<=M;++b) cache[a][b]=-1;
            auto fiber=[&](int a,int b) {
                int &value=cache[a][b]; if(value>=0) return value;
                const uint64_t *A=full.data()+size_t(p)*stride+size_t(a)*words;
                const uint64_t *B=bounded.data()+size_t(q)*stride+size_t(b)*words;
                value=0;
                for(int w=0;w<words;++w) value+=__builtin_popcountll(A[w]&B[w]);
                return value;
            };
            int witness=-1;
            for(int k=0;k<int(quadruples.size());++k) {
                auto v=quadruples[k];
                int first=fiber(v[0],v[1]), second=fiber(v[1],v[2]);
                if(first<=second && second<=fiber(v[2],v[3])) { witness=k; break; }
            }
            if(witness<0) {
                failures[ri].push_back(q);++hist[ri].back();
            } else {
                certificate[size_t(ri)*N+q]=static_cast<unsigned char>(witness);
                ++hist[ri][witness];
            }
        }
        #pragma omp atomic update
        ++completed;
        if(ri%200==0) {
            int completed_copy;
            #pragma omp atomic read
            completed_copy=completed;
            #pragma omp critical
            std::cerr<<"completed "<<completed_copy<<" / "<<reps.size()<<" rows\n";
        }
    }
    std::ofstream cert(stem+"_certificate.bin",std::ios::binary);
    cert.write("PP4CERT1",8);
    write_u32(cert,M);write_u32(cert,N);write_u32(cert,reps.size());
    write_u32(cert,quadruples.size());
    for(int r:reps) write_u32(cert,r);
    cert.write(reinterpret_cast<const char*>(certificate.data()),certificate.size());
    cert.close();
    std::ofstream fail(stem+"_failures.csv");
    fail<<"p_id,q_id\n";
    uint64_t failure_count=0;
    for(size_t ri=0;ri<reps.size();++ri) for(int q:failures[ri]) {
        fail<<reps[ri]<<','<<q<<'\n';++failure_count;
    }
    std::ofstream rows(stem+"_rows.csv");
    rows<<"p_id";
    for(size_t k=0;k<quadruples.size();++k)rows<<",w"<<k;
    rows<<",failures\n";
    for(size_t ri=0;ri<reps.size();++ri) {
        rows<<reps[ri];for(auto count:hist[ri])rows<<','<<count;rows<<'\n';
    }
    auto seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
    std::ofstream summary(stem+"_summary.json");
    summary<<"{\n  \"vertex_max\": "<<M<<",\n  \"strict_endpoint\": "<<M+1
        <<",\n  \"polynomial_count\": "<<N
        <<",\n  \"first_coordinate_representatives\": "<<reps.size()
        <<",\n  \"maps_checked\": "<<uint64_t(reps.size())*N
        <<",\n  \"all_maps_covered\": "<<uint64_t(N)*N
        <<",\n  \"bad_representative_maps\": "<<failure_count
        <<",\n  \"seconds\": "<<seconds<<"\n}\n";
    std::cout<<"endpoint="<<M+1<<" reps="<<reps.size()<<" maps="<<uint64_t(reps.size())*N
        <<" failures="<<failure_count<<" seconds="<<seconds<<'\n';
    return 0;
}
