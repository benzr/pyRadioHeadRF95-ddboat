LORA_PATH=/home/pi/git/pyRadioHeadRF95
export LD_LIBRARY_PATH=${LORA_PATH}
export PYTHONPATH=${LORA_PATH}
python ${LORA_PATH}/ddboat/rf_reliable_server.py
