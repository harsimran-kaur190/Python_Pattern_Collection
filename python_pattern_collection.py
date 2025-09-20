"""
****
****
****
****
"""
n=int(input("Enter the number of rows required: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        print("*",end="")
    print()
"""
*
**
***
****
"""
n=int(input("Enter the no of rows : "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    print()
"""
****
***
**
*
"""
n=int(input("Enter the no of rows : "))
for i in range(n+1,0,-1):
    for j in range(i):
        print("*",end="")
    print()
"""
1
1 2
1 2 3
1 2 3 4
"""
n=int(input("Enter the no of rows : "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(j,end=" ")
    print()
"""
1
2 2
3 3 3
4 4 4 4
"""
n=int(input("Enter the no of rows : "))
for i in range(1,n+1):
    for j in range(1,i+1):
        print(str(i),end=" ")
    print()
"""
   *
  * *
 * * *
* * * *
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
   for j in range(n-i):
      print(" ",end="")
   for i in range(i):
      print("* ",end="")
   print()
"""
   1
  1 2
 1 2 3
1 2 3 4
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
   for j in range(n-i):
      print(" ",end="")
   for j in range(1,i+1):
      print(j,end=" ")
   print() 
"""
* * * * *
 * * * *
  * * *
   * *
    *
"""
n=int(input("Enter the no of rows required: "))
for i in range(n,0,-1):
   for j in range(n-i):
      print(" ",end="")
   for i in range(i):
      print("* ",end="")
   print()
"""
when n is odd:
  *
 * *
* * *
 * *
  *
when n is even:
  *
 * *
* * *
* * *
 * *
  *
"""
n=int(input("Enter the no of rows required: "))
if n%2==1:
    for i in range(1,n//2+2):
        for j in range(n//2+1-i):
           print(" ",end="")
        for k in range(i):
           print("* ",end="")
        print()
    for i in range(n//2,0,-1):
        for j in range(n//2+1-i):
            print(" ",end="")
        for k in range(i):
            print("* ",end="")
        print()
else:
    for i in range(1,n//2+1):
        for j in range(n//2-i):
            print(" ",end="")
        for k in range(i):
           print("* ",end="")
        print()
    for i in range(n//2-1,0,-1):
        for j in range(n//2-i):
            print(" ",end="")
        for k in range(i):
            print("* ",end="")
        print()
"""
    1
  1 2 1
1 2 3 2 1
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
   for j in range(n-i):
      print(" ",end=" ")
   for k in range(1,i+1):
      print(k,end=" ")
   for k in range(i-1,0,-1):
      print(k,end=" ")
   print()
"""
*****
*   *
*   *
*****
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
   for j in range(1,n+1):
      if i==1 or i==n:
         print("*",end="")
      else:
         if j==1 or j==n:
            print("*",end="")
         else:
            print(" ",end="")
   print()
"""
   *
  * *
 *   *
*     *
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
   for j in range(n-i):
      print(" ",end="")
   for j in range(1,2*i):
      if j==1 or j==2*i-1:
         print("*",end="")
      else:
         print(" ",end="")
   print()
"""
    1 
   1 1
  1 2 1
 1 3 3 1
1 4 6 4 1 
"""
n = int(input("Enter the no of rows required: "))
num_list = [1]
for i in range(1, n + 1):
    for j in range(n-i):
      print(" ",end="")
    for num in num_list:
        print(num, end=" ")
    print()
    new_list = [1]
    for j in range(len(num_list) - 1):
        new_list.append(num_list[j] + num_list[j + 1])
    new_list.append(1) 
    num_list=new_list  
"""
when n=4:
*      *
**    **
***  ***
********
********
***  ***
**    **
*      *
"""
n=int(input("Enter the number of rows required: "))
for i in range(1,n+1):
    for j in range(i):
        print("*",end="")
    for j in range(2*(n-i)):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
for i in range(n,0,-1):
    for j in range(i):
        print("*",end="")
    for j in range(2*(n-i)):
        print(" ",end="")
    for j in range(i):
        print("*",end="")
    print()
"""
when n is even: (n=8)
********
 ******
  ****
   **
   **
  ****
 ******
********
when n is odd: (n==9)
********
 ******
  ****
   **
*********
   **
  ****
 ******
********
"""
n=int(input("Enter the no of rows required: "))
for i in range(n//2, 0, -1):
    for j in range(n//2 - i):
        print(" ",end="")
    for j in range(2*i):
        print("*",end="")
    print()
if n % 2 != 0:
    for j in range(n):
      print("*",end="")
    print()
for i in range(1,(n//2)+1):
    for j in range(n//2 - i):
        print(" ",end="")
    for j in range(2*i):
        print("*",end="")
    print()
"""
1
0 1
1 0 1
0 1 0 1
"""
l=[1]
n=int(input("Enter the no of rows required: "))
for i in range(0,n):
    row=[]
    for j in range(0,i+1):
        row.append(l[-1])
        l.append(0 if l[-1]==1 else 1)
    print(" ".join(map(str, row)))
"""
for n==3:
  *     *  
 * *   * *
*   * *   *
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for j in range(1,2*i):
        if j==1 or j==2*i-1:
            print("*",end="")
        else:
            print(" ",end="")
    for k in range(1,n-1):
      for s in range(2*(n-i)+1):
          print(" ",end="")
      for j in range(1,2*i):
        if j==1 or j==2*i-1:
          print("*",end="")
        else:
          print(" ",end="")
    print()
"""
when n is odd:
*     *
 *   *
  * *
   * 
  * *
 *   *
*     *
when n is even:
*      *
 *    * 
  *  *  
   **   
   **   
  *  *  
 *    * 
*      *
"""
n=int(input("Enter the no of lines required: "))
for i in range(1,n+1):
    for j in range(1,n+1):
        if j==i or j==n-i+1:
            print("*",end="")
        else:
            print(" ",end="")
    print() 
"""
when n is odd:(n=6)
   *
  * *
 *   *
*     *
 *   *
  * *
   *
when n is even:(n=7)
  *
 * *
*   *
*   *
 * *
  *
"""
n=int(input("Enter the no of rows required: "))
for i in range(1,(n+1)//2+1):
    for j in range((n+1)//2-i):
        print(" ",end="")
    for j in range(1,2*i):
        if j==1 or j==2*i-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
for i in range(n//2,0,-1):
    for j in range((n+1)//2-i):
        print(" ",end="")
    for j in range(1,2*i):
        if j==1 or j==2*i-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()