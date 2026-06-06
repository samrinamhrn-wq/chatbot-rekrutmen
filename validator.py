import re

def valid_profesi(text):
    return text.lower() in ["frontend developer", "backend developer"]
    # return text in ["1", "2"]

def valid_nama(text):
    return bool(re.fullmatch(r"[A-Za-z\s]+", text))

def valid_alamat(text):
    return len(text.strip()) >= 10

def valid_gender(text):
    return text.lower() in [
        "l",
        "p",
        "pria",
        "wanita",
        "laki-laki",
        "perempuan"
    ]

def valid_alasan(text):
    return len(text.strip()) >= 10

def valid_pendidikan(text):
    pendidikan = [
        "sma",
        "smk",
        "d3",
        "d4",
        "s1",
        "s2",
        "s3"
    ]

    return text.lower() in pendidikan

def valid_nilai(text):
    try:
        nilai = float(text)

        return 0 <= nilai <= 100

    except:
        return False

def valid_ijazah(text):
    return bool(re.fullmatch(r"[A-Za-z0-9\-\/]+", text))

def valid_pengalaman(text):
    return True