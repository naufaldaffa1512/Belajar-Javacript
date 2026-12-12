def akses_akun():
    while True:
        kepunyaan_akun = input(
            "Apakah Anda memiliki akun? (ya/tidak): "
        ).lower()

        if kepunyaan_akun == "ya":
            print("Silakan masuk ke akun Anda.")

            if login():
                return True
            else:
                return False

        elif kepunyaan_akun == "tidak":
            registrasi()

            print("\nSilakan login dengan akun baru Anda.")

            if login():
                return True
            else:
                return False

        else:
            print("Pilihan tidak valid. Silakan jawab ya atau tidak.")

def login():
    with open('Akun Nasabah.txt', 'r') as file:
        akun_customer = {}

        for line in file:
            username, password = line.strip().split(': ')
            akun_customer[username] = password

    kesempatan_login = 2
    percobaan_login = 0

    while percobaan_login < kesempatan_login:
        input_login = input('\nMasukkan nama akun anda: ')
        input_password = input('Masukkan password: ')

        if input_login not in akun_customer:
            print('Maaf, nama akun tidak ditemukan.')
            percobaan_login += 1

        elif input_password != akun_customer[input_login]:
            print('Maaf, password salah.')
            percobaan_login += 1

        else:
            return True

    print('\nMaaf, percobaan login anda habis.')
    return False


def registrasi():
    username = input("Masukkan nama akun baru: ")
    password = input("Masukkan password baru: ")

    with open('Akun Nasabah.txt', 'a') as file:
        file.write(f"{username}: {password}\n")

    print("Akun berhasil dibuat!")
    return True


def main():
    punya_akun = akses_akun()

    if punya_akun:
        print("Login berhasil!")
    else:
        print("Login gagal!")

if __name__ == "__main__":
    main()