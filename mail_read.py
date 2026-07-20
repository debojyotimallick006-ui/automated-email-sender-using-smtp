import pandas as pd
file_path="mails_list.xlsx"
df = pd.read_excel(file_path)
#print(df.head())
all_mails = []
def emails_extract():
    all_mails = df['Email'].dropna().tolist()
    mails_addr = []
    for emails in all_mails:
        cleaned_emails = emails.strip().lower()

        if cleaned_emails.endswith('.com') or cleaned_emails.endswith('.ac.in'):
            mails_addr.append(cleaned_emails.strip())

    return mails_addr
emails_extract()