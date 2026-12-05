from pathlib import Path

# Cerita ditulis apa adanya agar setiap adegan mudah divisualkan.

STORY = """Lampu untuk Ibu

Saat fajar ungu, Nara (9, jas hujan kuning, gigi ompong) melepas perahu kertas berisi perekam dari dermaga bambu. Pesan Ibu: "Pulang sebelum lampu menyala." Di pulau seberang, Ibu merawat mercusuar padam.

Di kabut, perahu tersangkut di punggung penyu raksasa. Nara berlari di jembatan tali, lonceng kakinya berdenting, melompat ke cangkang berlumut. Di mata penyu terpantul kapal mendekati karang.

Nara membuka payung merah; angin menangkapnya jadi layar. Penyu berenang, ombak memercik jadi bintang, perahu kertas memimpin. Saat senja oranye pecah, mereka tiba.

Ibu di tangga mercusuar, kurus, tangannya gemetar memegang korek basah. Nara menekan perekam: "Aku pulang. Sekarang giliranku menyalakan lampu." Ia menuang minyak, memanjat, menggesek korek keringnya. Cahaya emas menyapu laut; kapal berbelok selamat. Ibu tertawa sambil menangis, membuka lengan. Nara meluncur di pegangan tangga ke pelukannya. Penyu mengedip lalu menyelam.
"""


def main() -> None:
    # Direktori keluaran dibuat dulu bila belum tersedia.
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
