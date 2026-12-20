rekap_nilai = []
jumlah_mhs = int(input())

for i in range(jumlah_mhs):
  print(f"praktikan ke- {i+1}")
  nama = input("masukan nama : ")
  nilai_tugas = int(input("Masukkan nilai tugas"))
  nilai_uts = int(input("masukkan nilai uts"))
  nilai_uas = int(input("masukkan nilai uas"))

  rekap_nilai.append([nama,nilai_tugas,nilai_uts,nilai_uas])


  




for i in rekap_nilai:
  print(i)