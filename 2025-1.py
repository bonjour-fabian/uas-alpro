def simulasi(saldo_awal, setoran_bulanan, bulan_target):
  i = 1
  saldo_akhir = saldo_awal
  while i <= bulan_target:
    saldo_akhir = (saldo_akhir + setoran_bulanan)*1.01
    i+=1
  return saldo_akhir

saldo_awal = int(input("Saldo awal: Rp"))
setoran_bulanan = int(input("Setoran bulanan: Rp"))
bulan_target = int(input("Berapa bulan: "))

print() ##Enter

print(f"Jumlah bulan: {bulan_target} bulan")
print(f"Saldo akhir: Rp {simulasi(saldo_awal,setoran_bulanan,bulan_target):.2f}")