class bkacc:
  def __init__(self,bkno,holname,bal):
    self.bkno=bkno
    self.holname=holname
    self.bal=bal

  def disp(self):
    print(f"details:\n acc no.:{self.bkno} | holder name: {self.holname} | balance: {self.bal}")

b1=bkacc(101,"shruti",7000)
b1.disp()