from pathlib import Path

PROJECT_DIR = Path("/Users/ircmaclab/Desktop/amit/srp114962_k80_phyddle")
REVBAYES_BIN = Path("/Users/ircmaclab/Desktop/amit/tools/revbayes-v1.3.2/bin/rb")
PYTHON_BIN = Path("/opt/homebrew/bin/python3")

args = {
    # Project organization
    "step": "SFT",
    "verbose": "T",
    "dir": str(PROJECT_DIR),
    "prefix": "srp114962_k80",

    # Multiprocessing / hardware
    "use_parallel": "F",
    "use_cuda": "F",
    "num_proc": 1,

    # Simulation settings
    "sim_command": f"{PYTHON_BIN} {PROJECT_DIR / 'run_revbayes_batch.py'}",
    "sim_logging": "clean",
    "start_idx": 0,
    "end_idx": 64,
    "sim_batch_size": 8,

    # Format settings
    "encode_all_sim": "T",
    "num_char": 10,
    "num_states": 4,
    "min_num_taxa": 10,
    "max_num_taxa": 128,
    "tree_width": 128,
    "tree_encode": "extant",
    "brlen_encode": "height_brlen",
    "char_encode": "one_hot",
    "param_est": {
        "mu": "num",
        "kappa": "num",
    },
    "param_data": {
        "sample_frac": "num",
    },
    "tensor_format": "hdf5",
    "char_format": "nexus",
    "save_phyenc_csv": "F",

    # Train settings
    "num_epochs": 4,
    "num_early_stop": 2,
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
