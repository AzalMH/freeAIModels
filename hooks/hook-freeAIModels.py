from PyInstaller.utils.hooks import collect_submodules, collect_data_files

hiddenimports = collect_submodules('freeAIModels')
datas = collect_data_files('freeAIModels')
