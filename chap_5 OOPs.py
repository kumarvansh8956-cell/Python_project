# class is cvlassificaion of a object
class student1:
  name = "abc"
  roll_no = 226718192
  year = "3rd year"

a = student1()
print(a.name,
a.year, a.roll_no)

class student:
  def __init__(self, na, r_no, ye):
    print("it cumming")
    self.name = na
    self.r_no = r_no
    self.ye = ye
  @staticmethod
  def greet():
    print("hello!!!!!!")

vansh = student("Vansh",898787, 3)
print(vansh.name,vansh.r_no,vansh.ye)
vansh.greet()

class calc:
  def __init__(self,a,b):
    self.a = a
    self.b =b
  def sum(self):
    print(self.a + self.b)
  def sub(s):
    print(s.a - s.b)
  def mul(s):
    print(s.a*s.b)
  def div(s):
    print(s.a/s.b)
  def expo(s):
    print(s.a**s.b)

ca = calc(3,2)
ca.sum()
ca.sub()
ca.mul()
ca.div()
ca.expo