import csv
print("=== OPERATION OMEGA: HEALTHCARE RANSOMWARE FORENSIC REPORT ===")
print("Investigator: Somya Sharma | Roll No: 2301730129")
print("\n[1] RANSOM NOTE & IOC INDICATORS:")
print(open("evidence/ransom_note_README.txt").read())
print("[2] CRITICAL EDR & LATERAL MOVEMENT LOGS:")
[print(l.strip()) for l in open("evidence/hospital_edr_logs.log") if "ALERT" in l or "CRITICAL" in l]
total_files = sum(int(r["files_encrypted"]) for r in csv.DictReader(open("evidence/impact_assessment.csv")))
print(f"\n[3] TOTAL ENCRYPTED HOSPITAL FILES: {total_files:,} files")
