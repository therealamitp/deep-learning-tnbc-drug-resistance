from pathlib import Path

PROJECT_DIR = Path("/Users/ircmaclab/Desktop/amit/srp114962_resistance_sse_phyddle")

args = {
    # Project organization
    "step": "SFT",
    "verbose": "T",
    "dir": str(PROJECT_DIR),
    "prefix": "srp114962_resistance_sse",

    # Multiprocessing / hardware
    "use_parallel": "F",
    "use_cuda": "F",
    "num_proc": 1,

    # Simulation settings
    "sim_command": f"Rscript {PROJECT_DIR / 'sim_resistance_bisse.R'}",
    "sim_logging": "clean",
    "start_idx": 0,
    "end_idx": 64,
    "sim_batch_size": 8,

    # Format settings
    "encode_all_sim": "T",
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

    # Train settings
    "num_epochs": 6,
    "num_early_stop": 3,
    "prop_test": 0.10,
    "prop_val": 0.10,
    "prop_cal": 0.20,
    "cpi_coverage": 0.95,
    "cpi_asymmetric": "T",
    "trn_batch_size": 32,
    "loss_numerical": "mse",
    "optimizer": "adam",
    "learning_rate": 0.001,
    "activation_func": "relu",
    "log_offset": 1.0,

    # Estimate settings
    "warn_aux_outlier": 0.0001,
    "warn_lbl_outlier": 0.01,

    # Plot settings
    "plot_train_color": "blue",
    "plot_test_color": "purple",
    "plot_val_color": "red",
    "plot_aux_color": "green",
    "plot_label_color": "orange",
    "plot_emp_color": "black",
}
