#include <stdio.h>

int main() {
    int n1, n2, same = 1;
    scanf("%d",&n1);
    int a[n1];
    for(int i=0;i<n1;i++) scanf("%d",&a[i]);

    scanf("%d",&n2);
    int b[n2];
    for(int i=0;i<n2;i++) scanf("%d",&b[i]);

    if(n1 != n2) same = 0;
    else{
        for(int i=0;i<n1;i++)
            if(a[i] != b[i]) same = 0;
    }

    printf(same ? "True" : "False");
    return 0;
}
