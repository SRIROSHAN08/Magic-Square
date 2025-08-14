def magic_square(n):
    magicSquare=[]
    for i in range(n):
        l=[]
        for j in range(n):
            l.append(0)
        magicSquare.append(l)
        
    count=1
    i=n//2   #For position 1
    j=n-1
    num=n*n
    
    while(count<=num): 
        if(n==-1 and j==n): #condition
            i=0
            j=n-2
        else:
            if(j==n):
                j=0
            elif(i==-1):
                i=n-1
        
        if(magicSquare[i][j]!=0):
            i=i+1
            j=j-2
            continue
        else:
            magicSquare[i][j]=count
            count=count+1
        i=i-1
        j=j+1
    
    for i in range(n):
        for j in range(n):
            print(magicSquare[i][j], end=" ")
        print()
    print("The sum of rows/columns/diagonals:",n*(n**2+1)/2)
magic_square(9)
    
            
                