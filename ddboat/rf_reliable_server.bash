LORA_PATH=/home/pi/git/pyRadioHeadRF95
export LD_LIBRARY_PATH=${LORA_PATH}
export PYTHONPATH=${LORA_PATH}
server_id=1
if [ ! -z "$1" ]; then
  server_id=$1
fi
echo "set server : ${server_id}"
python ${LORA_PATH}/ddboat/rf_reliable_server.py ${server_id}

