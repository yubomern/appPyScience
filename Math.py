


GLOBAL_COUNT = 0 

class MathUtils:

    static_value  = "STATIC" 

    def __init__(self,x) :
        self.x = x 
    

    def square(self) :
        return self.x * self.x 

    
    @staticmethod 
    def add(a,b) :
        return  a + b 
    
    @classmethod 
    def get_static_value (cls) :
        return cls.static_value


if __name__ =='__main__' :
    
    GLOBAL_COUNT+=1
    shared_obj = MathUtils(10)
    obj = MathUtils(5)

    print("Square:", obj.square())
    print("Static add:", MathUtils.add(2, 3))
    print("Class value:", MathUtils.get_static_value())

    print("Shared object:", shared_obj.square())
    print("Global count:", GLOBAL_COUNT)

