arv = 1
while arv<30:
       if arv%2==0:
           continue
       else:
        print(arv)
       arv += 1
       arv=1
       while arv <=30:
           if arv%2==1:
            print(arv)
           arv+=1

           arv=1
           while True:
               if arv%2==1:
                print(arv)
               arv += 1
               if arv>30: break

               for arv in range(1,31):
                if arv%2==1:
                    print(arv)
               for arv in range(1,31,2):
                   print(arv)
