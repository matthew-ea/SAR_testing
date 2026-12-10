import pandas as pd
import oracledb


# -----------------------------------------------------------------------------
# Configuration
# -----------------------------------------------------------------------------

REGIONS = {
    "Anglian": "WIMSANPR",
    "Midlands": "WIMSMDPR",
    "North East": "WIMSNEPR",
    "North West": "WIMSNWPR",
    "Southern": "WIMSSOPR",
    "South West": "WIMSSWPR",
    "Thames": "WIMSTHPR",
}

USERNAME = "WQADBA"
PASSWORD = "friday"

sql = """
SELECT *
FROM MEASUREMENTS
WHERE 1 = 0
"""
# sql="""
# SELECT DISTINCT
#     DETE_CODE,
#     DETE_DESC
# FROM DETERMINANDS
# ORDER BY DETE_DESC
# """
# conn = oracledb.connect(
# user=USERNAME,
# password=PASSWORD,
# dsn="WIMSNEPR"
# )

# # sql = """
# # SELECT owner, table_name
# # FROM all_tables
# # ORDER BY owner, table_name
# # """

# df = pd.read_sql(sql, conn)

# print(df.head(100))

# df = pd.read_sql(sql, conn)
# print("Available columns:")
# for col in df.columns:
#     print(col)
# conn.close()

import pandas as pd
import oracledb

sql = """
SELECT DISTINCT
    d.DETE_CODE,
    d.DETE_DESC,
    d.DETE_UNIT,
    u.UNIT_DESC
FROM DETERMINANDS d
LEFT JOIN UNITS u
    ON d.DETE_UNIT = u.UNIT_CODE
ORDER BY d.DETE_DESC
"""


conn = oracledb.connect(
    user=USERNAME,
    password=PASSWORD,
    dsn="WIMSNEPR"
)

df = pd.read_sql(sql, conn)

# Save to Excel
output_file = "determinand_codes_units.xlsx"
df.to_excel(output_file, index=False)

print(f"Saved {len(df)} determinands to {output_file}")

conn.close()