# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from scaling_common import main, claims_v040

if __name__ == "__main__":
    main("0.4.0", {"primary": 7300000, "robustness": 7400000}, claims_v040)
