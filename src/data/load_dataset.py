import pandas as pd


DATASET_PATH = "data/Training Dataset.arff"


COLUMN_NAMES = [
    "having_IP_Address",
    "URL_Length",
    "Shortining_Service",
    "having_At_Symbol",
    "double_slash_redirecting",
    "Prefix_Suffix",
    "having_Sub_Domain",
    "SSLfinal_State",
    "Domain_registeration_length",
    "Favicon",
    "port",
    "HTTPS_token",
    "Request_URL",
    "URL_of_Anchor",
    "Links_in_tags",
    "SFH",
    "Submitting_to_email",
    "Abnormal_URL",
    "Redirect",
    "on_mouseover",
    "RightClick",
    "popUpWindow",
    "Iframe",
    "age_of_domain",
    "DNSRecord",
    "web_traffic",
    "Page_Rank",
    "Google_Index",
    "Links_pointing_to_page",
    "Statistical_report",
    "Result",
]


def load_dataset():
    df = pd.read_csv(
        DATASET_PATH,
        comment="@",
        header=None
    )

    df.columns = COLUMN_NAMES

    return df


if __name__ == "__main__":
    df = load_dataset()

    print("Dataset cargado correctamente.")
    print("Filas:", df.shape[0])
    print("Columnas:", df.shape[1])

    print("\nPrimeras filas:")
    print(df.head())

    print("\nDistribución de Result:")
    print(df["Result"].value_counts())