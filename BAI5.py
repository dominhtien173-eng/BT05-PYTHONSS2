print("===== HE THONG KIOSK PHAN LUONG TU PHUC VU =====")

patient_name = input(
    "Nhap ho va ten benh nhan (Vi du: Nguyen Van A): "
)

patient_age = int(input(
    "Nhap tuoi benh nhan (Vi du: 35): "
))

spo2_level = float(input(
    "Nhap chi so SpO2 (%) cua benh nhan (Vi du: 98): "
))

heart_rate = int(input(
    "Nhap nhip tim cua benh nhan (nhip/phut) (Vi du: 75): "
))

has_insurance = input(
    "Benh nhan co the BHYT khong? "
    "(Vui long chi nhap 'yes' hoac 'no'): "
).lower()


if spo2_level < 90 or heart_rate > 120:
    triage_level = "BAO DONG DO - CAP CUU KHAN"

elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage_level = "BAO DONG VANG - THEO DOI SAT"

else:
    triage_level = "XANH - KHAM THUONG"

basic_fee = 500000

if patient_age < 6 or patient_age >= 80:
    hospital_fee = 0

elif has_insurance == "yes":
    hospital_fee = basic_fee * 0.5

else:
    hospital_fee = basic_fee

print("\n")
print("===== PHIEU KHAM BENH DIEN TU =====")

print(f"Ho ten benh nhan : {patient_name}")
print(f"Tuoi              : {patient_age}")
print(f"SpO2              : {spo2_level}%")
print(f"Nhip tim          : {heart_rate} nhip/phut")

print("-----------------------------------")
print(f"PHAN LUONG Y KHOA : {triage_level}")
print("-----------------------------------")

print(f"Tam ung vien phi  : {hospital_fee:,.0f} VND")


print("\n")
print("===== SYSTEM LOG =====")

print(f"patient_name  = {patient_name} | {type(patient_name)}")
print(f"patient_age   = {patient_age} | {type(patient_age)}")
print(f"spo2_level    = {spo2_level} | {type(spo2_level)}")
print(f"heart_rate    = {heart_rate} | {type(heart_rate)}")
print(f"has_insurance = {has_insurance} | {type(has_insurance)}")
print(f"hospital_fee  = {hospital_fee} | {type(hospital_fee)}")