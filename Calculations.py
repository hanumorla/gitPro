class Calc():
    def add(a,b):
        return a+b
    def sub(a,b):
            return a-b
    def mul(a,b):
            return a*b
    def div(a,b):
            return a/b
def getResult(req,a,b):
      if "+" in req or "add" in req or "addition" in req:
            return Calc.add(a,b)
      elif "-" in req or "sub" in req or "substract" in req:
            return Calc.sub(a,b)
      elif "*" in req or "mul" in req or "multiplication" in req:
                  return Calc.mul(a,b)
      elif "/" in req or "div" in req or "division" in req:
                  return Calc.div(a,b)
      else:
             return "not able to answer your query at present, still in developing"
print(getResult("add two numbers",90,100))