
"""
PesaPap Data Cleaning Module
Assignment 6A - Track B

Reusable cleaning functions and detailed data-quality audit log.
"""

import pandas as pd


# ==================================================
# 1. CONFIGURATION
# ==================================================

START_DATE = pd.Timestamp("2025-01-01")
END_DATE = pd.Timestamp("2025-12-31")

VALID_COUNTIES = {
    "Nairobi", "Kiambu", "Mombasa", "Nakuru",
    "Machakos", "Kisumu", "Uasin Gishu",
    "Kakamega", "Meru", "Kajiado"
}

VALID_ACQUISITION_CHANNELS = {
    "Social Media", "Referral", "Agent",
    "Digital Ads", "Branch"
}

VALID_CUSTOMER_TYPES = {
    "Individual", "Small Business"
}

VALID_PRODUCTS = {
    "Airtime", "Bill Pay", "Send Money", "Merchant Pay"
}

VALID_STATUSES = {
    "Successful", "Failed", "Reversed"
}

VALID_TRANSACTION_CHANNELS = {
    "App", "USSD", "Agent"
}

VALID_ONBOARDING_METHODS = {
    "Assisted", "Self-service"
}

VALID_COMPLETION_STATUSES = {
    "Completed", "Incomplete"
}


# ==================================================
# 2. MAIN CLEANING FUNCTION
# ==================================================

def clean_dataset(
    df,
    dataset_name,
    valid_customer_ids=None,
    signup_dates=None
):
    """
    Clean a PesaPap dataset and return the cleaned data
    together with a detailed cleaning audit log.
    """

    clean_df = df.copy()
    log_entries = []

    # --------------------------------------------------
    # AUDIT LOGGING HELPER
    # --------------------------------------------------

    def record(
        dimension,
        operation,
        before,
        after,
        reason,
        corrected=0
    ):
        removed = before - after

        log_entries.append({
            "dataset": dataset_name,
            "dimension": dimension,
            "operation": operation,
            "rows_before": before,
            "rows_after": after,
            "rows_removed": removed,
            "rows_corrected": corrected,
            "rows_affected": removed + corrected,
            "reason": reason
        })

    # --------------------------------------------------
    # 3. USERS DATASET
    # --------------------------------------------------

    if dataset_name == "users":

        # Remove duplicate customer IDs
        before = len(clean_df)

        clean_df = clean_df.drop_duplicates(
            subset=["customer_id"],
            keep="first"
        ).copy()

        record(
            "Uniqueness",
            "Remove duplicate customer IDs",
            before,
            len(clean_df),
            "Each customer must have one unique profile."
        )

        # Remove missing customer IDs
        before = len(clean_df)

        clean_df = clean_df.dropna(
            subset=["customer_id"]
        ).copy()

        record(
            "Completeness",
            "Remove missing customer IDs",
            before,
            len(clean_df),
            "Customer IDs are required for linking datasets."
        )

        # Parse signup dates
        before = len(clean_df)

        clean_df["signup_date"] = pd.to_datetime(
            clean_df["signup_date"],
            errors="coerce"
        )

        clean_df = clean_df.dropna(
            subset=["signup_date"]
        ).copy()

        record(
            "Validity",
            "Parse and remove invalid signup dates",
            before,
            len(clean_df),
            "Signup dates must be valid dates."
        )

        # Check reporting period
        before = len(clean_df)

        date_mask = clean_df["signup_date"].between(
            START_DATE,
            END_DATE
        )

        clean_df = clean_df.loc[date_mask].copy()

        record(
            "Timeliness",
            "Check signup reporting period",
            before,
            len(clean_df),
            "Signup dates must fall within 2025."
        )

        # Fill missing counties
        before = len(clean_df)

        missing_count = int(clean_df["county"].isna().sum())

        clean_df["county"] = clean_df["county"].fillna(
            "Unknown"
        )

        record(
            "Completeness",
            "Fill missing counties",
            before,
            len(clean_df),
            f"Filled {missing_count} missing counties with Unknown.",
            corrected=missing_count
        )

        # Standardise invalid counties
        before = len(clean_df)

        invalid_mask = ~clean_df["county"].isin(
            VALID_COUNTIES | {"Unknown"}
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[invalid_mask, "county"] = "Unknown"

        record(
            "Validity",
            "Standardise county categories",
            before,
            len(clean_df),
            f"Replaced {invalid_count} invalid county values.",
            corrected=invalid_count
        )

        # Standardise acquisition channels
        before = len(clean_df)

        invalid_mask = ~clean_df["acquisition_channel"].isin(
            VALID_ACQUISITION_CHANNELS
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "acquisition_channel"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise acquisition channels",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

        # Standardise customer types
        before = len(clean_df)

        invalid_mask = ~clean_df["customer_type"].isin(
            VALID_CUSTOMER_TYPES
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "customer_type"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise customer types",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

    # --------------------------------------------------
    # 4. TRANSACTIONS DATASET
    # --------------------------------------------------

    elif dataset_name == "transactions":

        # Remove duplicate transaction IDs
        before = len(clean_df)

        clean_df = clean_df.drop_duplicates(
            subset=["transaction_id"],
            keep="first"
        ).copy()

        record(
            "Uniqueness",
            "Remove duplicate transaction IDs",
            before,
            len(clean_df),
            "Each transaction must have one unique ID."
        )

        # Remove missing customer references
        before = len(clean_df)

        clean_df = clean_df.dropna(
            subset=["customer_id"]
        ).copy()

        record(
            "Completeness",
            "Remove missing customer references",
            before,
            len(clean_df),
            "Transactions must reference a customer."
        )

        # Validate customer references
        if valid_customer_ids is not None:

            before = len(clean_df)

            clean_df = clean_df[
                clean_df["customer_id"].isin(
                    valid_customer_ids
                )
            ].copy()

            record(
                "Accuracy",
                "Validate customer references",
                before,
                len(clean_df),
                "Transactions must link to existing customers."
            )

        # Parse transaction dates
        before = len(clean_df)

        clean_df["transaction_date"] = pd.to_datetime(
            clean_df["transaction_date"],
            errors="coerce"
        )

        clean_df = clean_df.dropna(
            subset=["transaction_date"]
        ).copy()

        record(
            "Validity",
            "Parse transaction dates",
            before,
            len(clean_df),
            "Invalid date strings are removed."
        )

        # Validate reporting period
        before = len(clean_df)

        date_mask = clean_df["transaction_date"].between(
            START_DATE,
            END_DATE
        )

        clean_df = clean_df.loc[date_mask].copy()

        record(
            "Timeliness",
            "Validate transaction reporting period",
            before,
            len(clean_df),
            "Transactions must fall within 2025."
        )

        # Check transaction dates against signup dates
        if signup_dates is not None:

            before = len(clean_df)

            customer_signup = clean_df["customer_id"].map(
                signup_dates
            )

            valid_dates = (
                customer_signup.notna()
                & (
                    clean_df["transaction_date"]
                    >= customer_signup
                )
            )

            clean_df = clean_df.loc[
                valid_dates
            ].copy()

            record(
                "Accuracy",
                "Check transaction dates against signup dates",
                before,
                len(clean_df),
                "Transactions cannot precede customer signup."
            )

        # Validate transaction amounts
        before = len(clean_df)

        clean_df["amount_kes"] = pd.to_numeric(
            clean_df["amount_kes"],
            errors="coerce"
        )

        valid_amounts = (
            clean_df["amount_kes"].notna()
            & (clean_df["amount_kes"] > 0)
        )

        clean_df = clean_df.loc[
            valid_amounts
        ].copy()

        record(
            "Validity",
            "Remove invalid transaction amounts",
            before,
            len(clean_df),
            "Transaction amounts must be positive numbers."
        )

        # Standardise product categories
        before = len(clean_df)

        invalid_mask = ~clean_df["product"].isin(
            VALID_PRODUCTS
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "product"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise product categories",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

        # Standardise transaction statuses
        before = len(clean_df)

        invalid_mask = ~clean_df["transaction_status"].isin(
            VALID_STATUSES
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "transaction_status"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise transaction statuses",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

        # Standardise transaction channels
        before = len(clean_df)

        invalid_mask = ~clean_df["transaction_channel"].isin(
            VALID_TRANSACTION_CHANNELS
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "transaction_channel"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise transaction channels",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

    # --------------------------------------------------
    # 5. ONBOARDING DATASET
    # --------------------------------------------------

    elif dataset_name == "onboarding":

        # Remove duplicate onboarding records
        before = len(clean_df)

        clean_df = clean_df.drop_duplicates(
            subset=["customer_id"],
            keep="first"
        ).copy()

        record(
            "Uniqueness",
            "Remove duplicate onboarding records",
            before,
            len(clean_df),
            "Each customer should have one onboarding record."
        )

        # Remove missing customer IDs
        before = len(clean_df)

        clean_df = clean_df.dropna(
            subset=["customer_id"]
        ).copy()

        record(
            "Completeness",
            "Remove missing customer IDs",
            before,
            len(clean_df),
            "Customer IDs are required."
        )

        # Validate customer references
        if valid_customer_ids is not None:

            before = len(clean_df)

            clean_df = clean_df[
                clean_df["customer_id"].isin(
                    valid_customer_ids
                )
            ].copy()

            record(
                "Accuracy",
                "Validate onboarding customer references",
                before,
                len(clean_df),
                "Onboarding records must link to existing customers."
            )

        # Standardise onboarding methods
        before = len(clean_df)

        invalid_mask = ~clean_df["onboarding_method"].isin(
            VALID_ONBOARDING_METHODS
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "onboarding_method"
        ] = "Unknown"

        record(
            "Completeness",
            "Standardise onboarding methods",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

        # Validate activation flags
        before = len(clean_df)

        clean_df["activation_30d"] = (
            clean_df["activation_30d"]
            .astype("boolean")
            .fillna(False)
            .astype(bool)
        )

        record(
            "Validity",
            "Validate activation flags",
            before,
            len(clean_df),
            "Activation values must be Boolean."
        )

        # Standardise onboarding completion
        before = len(clean_df)

        invalid_mask = ~clean_df["onboarding_completion"].isin(
            VALID_COMPLETION_STATUSES
        )

        invalid_count = int(invalid_mask.sum())

        clean_df.loc[
            invalid_mask,
            "onboarding_completion"
        ] = "Unknown"

        record(
            "Consistency",
            "Standardise onboarding completion",
            before,
            len(clean_df),
            f"Replaced {invalid_count} missing or invalid values.",
            corrected=invalid_count
        )

    else:

        raise ValueError(
            "dataset_name must be users, transactions, or onboarding."
        )

    # --------------------------------------------------
    # 6. FINAL OUTPUT
    # --------------------------------------------------

    clean_df = clean_df.reset_index(drop=True)

    cleaning_log = pd.DataFrame(log_entries)

    return clean_df, cleaning_log
