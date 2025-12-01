import pandas as pd

# === File paths (adjust as needed) ===
CSV_1 = "examples/Pitchbook_Batch1.csv"               # Columns: name, url
CSV_2 = "outputs/outputs_Batch1.csv"           # Columns: company_name, url, domain, raw_markdown, content_length
CSV_3 = "outputs/Batch1_slimmed_data.csv"           # Columns: company_name, url, domain, original_length, slimmed_length, slimmed_text, chunking_method
CSV_4 = "outputs/Batch1_final_table.csv" # Columns:
# === Load CSV files ===
df1 = pd.read_csv(CSV_1)
df2 = pd.read_csv(CSV_2)
df3 = pd.read_csv(CSV_3)
df4 = pd.read_csv(CSV_4)

# === Normalize URLs ===
def normalize_url(url):
    if isinstance(url, str):
        return url.strip().lower().rstrip('/')
    return url

df1['url_norm'] = df1['url'].apply(normalize_url)
df2['url_norm'] = df2['url'].apply(normalize_url)
df3['url_norm'] = df3['url'].apply(normalize_url)

# === Collect URLs from each stage ===
urls_1 = set(df1['url_norm'])
urls_2 = set(df2['url_norm'])
urls_3 = set(df3['url_norm'])

# === Combine all unique URLs into a single DataFrame ===
all_urls = pd.DataFrame(sorted(urls_1 | urls_2 | urls_3), columns=['url_norm'])

# === Check presence in each CSV ===
all_urls['in_csv1'] = all_urls['url_norm'].isin(urls_1)
all_urls['in_csv2'] = all_urls['url_norm'].isin(urls_2)
all_urls['in_csv3'] = all_urls['url_norm'].isin(urls_3)

# === Add name / company_name info if available ===
# (left join to preserve order)
all_urls = all_urls.merge(df1[['url_norm', 'name']], on='url_norm', how='left')
all_urls = all_urls.merge(df2[['url_norm', 'company_name']], on='url_norm', how='left', suffixes=('_csv1', '_csv2'))
all_urls = all_urls.merge(df3[['url_norm', 'company_name']], on='url_norm', how='left', suffixes=('', '_csv3'))

# === Reorder columns for clarity ===
cols = [
    'url_norm', 
    'name', 
    'company_name', 
    'company_name_csv3', 
    'in_csv1', 
    'in_csv2', 
    'in_csv3'
]
summary_df = all_urls[cols].rename(columns={
    'name': 'name_csv1',
    'company_name': 'company_name_csv2',
    'company_name_csv3': 'company_name_csv3'
})

# === Save summary ===
summary_df.to_csv("outputs/Batch1_website_stage_summary.csv", index=False)

# === Print a short summary ===
total_urls = len(summary_df)
lost_after_crawling = len(summary_df[(summary_df['in_csv1']) & (~summary_df['in_csv2'])])
lost_after_slimming = len(summary_df[(summary_df['in_csv2']) & (~summary_df['in_csv3'])])

print(f"Total unique URLs across all CSVs: {total_urls}")
print(f"Lost after crawling (1 → 2): {lost_after_crawling}")
print(f"Lost after slimming (2 → 3): {lost_after_slimming}\n")

print("✅ Summary CSV saved")
print("Columns: [url_norm, name_csv1, company_name_csv2, company_name_csv3, in_csv1, in_csv2, in_csv3]")