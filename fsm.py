from enum import Enum,auto
from validator import *
#from soal import soal
class State(Enum):
    
    Start=auto()
    Input_profesi_dipilih=auto()#pilih profesi juga disini
    Input_data_diri_nama=auto()
    Input_data_diri_alamat=auto()
    Input_data_diri_gender=auto()
    Input_data_diri_alasan=auto()
    Input_data_pendidikan_terakhir=auto()#input pengalaman juga disini
    Input_data_pendidikan_mean_nilai=auto()
    Input_data_pendidikan_ijazah=auto()#no ijazah
    Input_data_pendidikan_pengalaman=auto()
    
    Test=auto()
    Hasil=auto()
    End=auto()

class Rekrutmen:
    def __init__(self):
        self.state=State.Start #ada di state start
        #self.state=State.Test#untuk uji tiap state
        self.respon=""
        self.nama=""
        self.alamat=""
        self.gender=""
        self.alasan=""
        self.profesi=""#profesi yang dipilih
        self.pendidikan=""#pendidikan terakhir
        self.nilai_mean=""
        self.ijazah=""#no ijazah
        self.pengalaman=""
        self.jawaban=[]
        self.score=""
        self.faseTest=""

    def proses(self, text):

        if (self.state == State.Start):
            self.respon = (
                "Selamat datang\n"
                "Pilih profesi:\n"
                "1. Frontend Developer\n"
                "2. Backend Developer"
            )
            self.state = State.Input_profesi_dipilih

        elif (self.state == State.Input_profesi_dipilih):
            if(text=="back"):#kembali
                self.state=State.Start
                return

            elif not valid_profesi(text):
                self.respon = (
                    "Pilihan tidak valid\n"
                    "1. Frontend Developer\n"
                    "2. Backend Developer"
                )
                return

            self.profesi = text
            self.respon = "Masukkan nama anda:"
            self.state = State.Input_data_diri_nama

        elif (self.state == State.Input_data_diri_nama):
            if(text=="back"):#kembali
                self.state=State.Input_profesi_dipilih
                return
            elif not valid_nama(text):
                self.respon = "Nama hanya boleh huruf dan spasi."
                return

            self.nama = text
            self.respon = "Masukkan alamat anda:"
            self.state = State.Input_data_diri_alamat

        elif (self.state == State.Input_data_diri_alamat):


            if(text=="back"):#kembali
                self.state=State.Input_data_diri_nama
                return

            elif not valid_alamat(text):
                self.respon = "Alamat minimal 10 karakter."
                return

            self.alamat = text
            self.respon = "Gender anda (L/P):"
            self.state = State.Input_data_diri_gender

        elif (self.state == State.Input_data_diri_gender):

            if(text=="back"):#kembali
                self.state=State.Input_data_diri_alamat
                return

            elif not valid_gender(text):
                self.respon = "Masukkan L/P atau Pria/Wanita."
                return

            self.gender = text
            self.respon = "Alasan anda memilih profesi ini:"
            self.state = State.Input_data_diri_alasan

        elif (self.state == State.Input_data_diri_alasan):

            if(text=="back"):#kembali
                self.state=State.Input_data_diri_gender
                return

            elif not valid_alasan(text):
                self.respon = "Alasan minimal 10 karakter."
                return

            self.alasan = text
            self.respon = "Pendidikan terakhir (SMA/SMK/D3/D4/S1/S2/S3):"
            self.state = State.Input_data_pendidikan_terakhir

        elif (self.state == State.Input_data_pendidikan_terakhir):

            if(text=="back"):#kembali
                self.state=State.Input_data_diri_alasan
                return

            elif not valid_pendidikan(text):
                self.respon = "Pendidikan harus SMA, SMK, D3, D4, S1, S2, atau S3."
                return

            self.pendidikan = text
            self.respon = "Nilai rata-rata:"
            self.state = State.Input_data_pendidikan_mean_nilai

        elif (self.state == State.Input_data_pendidikan_mean_nilai):

            if(text=="back"):#kembali
                self.state=State.Input_data_pendidikan_terakhir
                return

            elif not valid_nilai(text):
                self.respon = "Nilai harus berupa angka 0 - 100."
                return

            self.nilai_mean = text
            self.respon = "Masukkan nomor ijazah:"
            self.state = State.Input_data_pendidikan_ijazah

        elif (self.state == State.Input_data_pendidikan_ijazah):
            if(text=="back"):#kembali
                self.state=State.Input_data_pendidikan_mean_nilai
                return

            elif not valid_ijazah(text):
                self.respon = "Nomor ijazah tidak valid."
                return

            self.ijazah = text
            self.respon = "Masukkan pengalaman anda jika ada:"
            self.state = State.Input_data_pendidikan_pengalaman

        elif (self.state == State.Input_data_pendidikan_pengalaman):

            if(text=="back"):#kembali
                self.state=State.Input_data_pendidikan_ijazah
                return

            elif not valid_pengalaman(text):
                self.respon = "Data pengalaman tidak valid."
                return

            self.pengalaman = text

            self.respon = (
                f"Data berhasil disimpan.\n\n"
                f"Nama: {self.nama}\n"
                f"Profesi: {self.profesi}\n"
                f"Pendidikan: {self.pendidikan}\n"
                f"Nilai: {self.nilai_mean}\n\n"
                f"Ketik YA untuk memulai tes."
            )

            self.state = State.Test

        elif (self.state == State.Test):
            if(text=="back"):#kembali
                self.state=State.Input_data_pendidikan_pengalaman
                return

            elif text.lower() != "ya":
                self.respon = "Ketik YA untuk memulai tes."
                return

            self.faseTest = "ya"
            self.respon = "Silahkan ke ujian."
            self.state = State.Hasil
            # for i in range(0,len(soal[self.profesi])):
            #     print(pertanyaan=soal[self.profesi][i]["pertanyaan"])#sementara memakai print
            #     for j in range(0,len(soal[self.profesi][i]["opsi"])):
            #         print(soal[self.profesi][i]["opsi"][j])
            #     self.jawaban.append(input("jawaban"))
           # print(self.jawaban)

            #apakah soal harus ditaruh direspon atau tempat sendiri???????
            #masih belum terpikirkan

            




        
        
