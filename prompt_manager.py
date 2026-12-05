import re

class PrromptTemplate:
    def __init__(self, nama_template: str, template_str: str):
        self.nama_template = nama_template
        self.template_str = template_str
        self.variable_wajib = re.findall(r'\{\{(\w+)\}\}', template_str)

    def render(self, **kwargs) -> str:
        hilang = [var for var in self.variable_wajib if var not in kwargs]
        if hilang: 
            raise ValueError(f"Variable wajib {hilang} tidak ditemukan dalam argumen.")

        hasil_prompt = self.template_str
        for kunci, nilai in kwargs.items():
            hasil_prompt = hasil_prompt.replace(f"{{{{{kunci}}}}}", str(nilai))

        jumlah_kata = len(hasil_prompt.split())
        estimasi_token = round(jumlah_kata * 1.33)

        return {
            "template": self.nama_template,
            "prompt_final": hasil_prompt,
            "jumlah_kata": jumlah_kata,
            "estimasi_token": estimasi_token
        }
if __name__ == "__main__":
    template_ringkasan = PrromptTemplate(
        nama_template = "ringkasanDokumen",
        template_str = (
            "Bertindaklah sebagai {{peran}}. Ringkas teks berikut dengan gaya bahasa "
            "{{gaya_bahasa}} maksimal {{batas_kalimat}} kalimat:\n\nTeks: {{konten}}"
        )
    )

output = template_ringkasan.render(
    peran = "senior engineer",
    gaya_bahasa = "formal",
    batas_kalimat = 3,
    konten = "Ini adalah contoh teks yang akan diringkas. Teks ini berisi beberapa informasi penting yang perlu disampaikan secara singkat dan jelas."
)

print( "====== Hasil Render Prompt ======")
for k, v in output.items():
    print(f"{k}: {v}")