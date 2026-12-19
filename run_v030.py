# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
from scaling_common import main, claims_v030

if __name__ == "__main__":
    main("0.3.0", {"primary": 7100000, "robustness": 7200000}, claims_v030)
