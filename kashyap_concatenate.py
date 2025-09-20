import pandas as pd

# === Load data ===
main_file = "C:/Users/manda/OneDrive/Desktop/Test_Parameter_Estimation/MAIN_TEST_FILE_WITH_POST_PREDICTIONS_CLEAN.csv"
sheet1_file = "C:/Users/manda/OneDrive/Desktop/Test_Parameter_Estimation/MAIN_TEST_FILE_WITH_POST_PREDICTIONS_CLEAN_Sheet1.csv"

# Ensure proper encoding for Hindi text
df_main = pd.read_csv(main_file, encoding="utf-8")
df_ids = pd.read_csv(sheet1_file, encoding="utf-8")

# Clean column names (remove accidental spaces)
df_main.columns = df_main.columns.str.strip()
df_ids.columns = df_ids.columns.str.strip()

# --- Step 1: REQUIRED ids ---
REQUIRED_TRANSCRIPTS_IDS = [
    "000fde2f-260a-41df-8dd2-f4e936578ed7",
    "05f740a8-14a9-4ad4-9f64-6a42ff4a08ea",
    "0b4a4181-a262-4d2a-b17b-1479d08fc8b5",
    "0ba2aaa9-a265-4115-89b3-77369627df12",
    "1204ef1f-86dc-4c33-9f69-fac48416077a",
    "197b690e-8aad-4fe0-9fcf-1d51c5091014",
    "1ba09b3b-ffaf-41da-8736-c38217e06362",
    "1d1d526e-f87a-463c-a603-57b760751f46",
    "1d556cab-a0e0-4fed-b27c-0b4d33d62c57",
    "2477945d-6262-4ed1-8606-c45aa160d9de",
    "2830ba09-9e7d-4bf3-a492-77f1918e9878",
    "2e22c243-8a79-4748-9c14-a2c229855760",
    "3e18b04f-db29-4474-8030-f7cf98824d41",
    "3e6524b6-3f01-4fb5-acce-453406d7f76e",
    "43b7e5e2-64e2-46c7-948b-d5c5b6514889",
    "4714a11d-a33c-4067-baf0-ab7a4564e6ea",
    "50186d80-5a71-4626-9a6a-f721a5370430",
    "64dda00f-c5c7-4c1c-b93f-0d8da5ec3179",
    "674aede0-c3c5-4373-8033-79440aeb4a77",
    "691b6c9e-c8dc-4f29-9b0a-abf011d1c92e",
    "b0416da5-df96-4a5a-bb36-e7944f004da3",
    "b9c8b764-ee86-4764-bd7e-11f4e69a471a",
    "c85e9d63-6a1f-484b-a890-8c2827a4b4f2",
    "cb46e7a0-9ca4-4472-8de4-9818b3bb41f8",
    "cc6665ba-2cb6-40a8-b83b-0ab3587e359f",
    "d17e4847-59ee-4f10-b7e1-c8b17f8d82f3",
    "d29747c2-fb81-44d3-aded-3f41d0642d18",
    "d317dffb-ce54-4290-8fd1-21ffbe577bb7",
    "d9f89f9e-2bff-457f-86c4-7db1937db90a",
    "e0c1b0e3-5efd-4e58-a307-7ae4be39d20c"
]

# --- Step 2: Get intersection between Sheet1 IDs and REQUIRED_TRANSCRIPTS_IDS ---
highlighted_ids = set(df_ids['conversation_id'].unique())
valid_ids = highlighted_ids.intersection(REQUIRED_TRANSCRIPTS_IDS)

# --- Step 3: Filter main file only with valid IDs ---
df_filtered = df_main[df_main['conversation_id'].isin(valid_ids)]

# --- Step 4: Concatenate conversations as "Speaker: Text" ---
def concat_conversation(group):
    return "\n".join([f"{row['Manual_QA_on_colomn_B']}: {row['transcript']}" 
                      for _, row in group.iterrows()])

df_output = (
    df_filtered
    .groupby("conversation_id", sort=False)  # keep original order
    .apply(concat_conversation)
    .reset_index()
)

df_output.columns = ["conversation_id", "concatenated_conversation"]

# --- Step 5: Save with UTF-8-SIG to preserve Hindi in Excel ---
output_file = "filtered_conversations.csv"
df_output.to_csv(output_file, index=False, encoding="utf-8-sig")

print(f"✅ Done! Saved {len(df_output)} conversations to {output_file}")
