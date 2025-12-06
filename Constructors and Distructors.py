class employee:

    #constructors creat the object
    def __init__(self): #comstruction first gets called
        print('employee created')

        #delete

    def __del__(self) :
        print('destructor called, employee deleted')
obj = employee()
del obj
        
    

