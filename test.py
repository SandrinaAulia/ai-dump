import pandas as pd
# import mysql.connector
# from mysql.connector import Error

# file_path = 'LIST_ODP_SAMARINDA.xlsx'
# excel_file = pd.ExcelFile(file_path)

# required_sheets = ['AGN', 'SGK', 'MBD', 'TSN', 'BOT', 'TMD', 'KOB', 'SMR', 'KBG']

# sheets_to_keep = {sheet_name: pd.read_excel(file_path, sheet_name=sheet_name) for sheet_name in excel_file.sheet_names if sheet_name in required_sheets}

# import pandas as pd
# import mysql.connector
# from mysql.connector import Error

# # 1. Baca file Excel dan ambil sheet yang diperlukan
# file_path = 'LIST_ODP_SAMARINDA.xlsx'  # Ganti dengan path file yang sesuai
# excel_file = pd.ExcelFile(file_path)


# required_sheets = ['AGN', 'SGK', 'MBD', 'TSN', 'BOT', 'TMD', 'KOB', 'SMR', 'KBG']

# sheets_to_keep = {sheet_name: pd.read_excel(file_path, sheet_name=sheet_name) for sheet_name in excel_file.sheet_names if sheet_name in required_sheets}


# # # 2. Menyimpan file Excel yang hanya berisi sheet yang diperlukan
# # output_file_path = '/mnt/data/filtered_file.xlsx'
# # with pd.ExcelWriter(output_file_path) as writer:
# #     for sheet_name, data in sheets_to_keep.items():
# #         data.to_excel(writer, sheet_name=sheet_name, index=False)

# # print(f"File dengan sheet yang diperlukan telah disimpan di {output_file_path}")

# # 3. Koneksi ke MySQL untuk mendapatkan nama tabel (opsional)
# try:
#     connection = mysql.connector.connect(
#         host='localhost',  # Ganti dengan host MySQL kamu
#         database='nama_database',  # Ganti dengan nama database kamu
#         user='root',  # Ganti dengan username MySQL kamu
#         password='password'  # Ganti dengan password MySQL kamu
#     )

#     if connection.is_connected():
#         print("Berhasil terhubung ke MySQL")

#         # 4. Membuka file untuk menulis query SQL
#         with open("output.sql", "w") as sql_file:
#             # Loop untuk setiap sheet di Excel
#             for sheet_name, data in sheets_to_keep.items():
#                 print(f"Mengolah sheet: {sheet_name}")
                
#                 # Loop untuk setiap baris di sheet
#                 for index, row in data.iterrows():
#                     # Buat query SQL INSERT untuk setiap baris
#                     # Ganti 'kolom1', 'kolom2' sesuai dengan kolom yang ada di Excel
#                     query = f"INSERT INTO {sheet_name} (kolom1, kolom2, kolom3) VALUES ('{row['kolom1']}', '{row['kolom2']}', '{row['kolom3']}');\n"
#                     sql_file.write(query)
                    
#             print("SQL insert queries telah ditulis ke output.sql")

# except Error as e:
#     print("Error saat koneksi ke MySQL", e)

# finally:
#     if connection.is_connected():
#         connection.close()
#         print("Koneksi MySQL ditutup")


df = pd.read_excel('D:\KULIAH\MAGANG\LIST_ODP_SAMARINDA.xlsx')
print(df.head())

