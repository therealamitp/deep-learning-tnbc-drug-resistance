from pathlib import Path

PROJECT_DIR = Path("/Users/ircmaclab/Desktop/amit/srp114962_resistance_sse_phyddle")

args = {
    # Project organization
    "step": "FE",
    "verbose": "T",
    "dir": str(PROJECT_DIR),
    "prefix": "srp114962_resistance_sse",
    "emp_prefix": "KTN102_first_pass",
    "no_sim": True,

    # Multiprocessing / hardware
    "use_parallel": "F",
    "use_cuda": "F",
    "num_proc": 1,

    # Format settings
    "num_char": 1,
    "num_states": 2,
    "min_num_taxa": 20,
    "max_num_taxa": 300,
    "tree_width": 128,
    "tree_encode": "extant",
    "brlen_encode": "height_brlen",
    "char_encode": "integer",
    "param_est": {
        "log10_lambda_nonres": "num",
        "log10_lambda_res": "num",
        "log10_q01": "num",
        "log10_q10": "num",
    },
    "param_data": {
        "log10_sample_frac": "num",
    },
    "tensor_format": "hdf5",
    "char_format": "csv",
    "save_phyenc_csv": "F",

    # Train / estimate settings needed for loading the trained network
    "log_offset": 1.0,
    "warn_aux_outlier": 0.0001,
    "warn_lbl_outlier": 0.01,
}
