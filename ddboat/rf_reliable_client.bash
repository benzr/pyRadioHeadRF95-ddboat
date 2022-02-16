LORA_PATH=/home/pi/git/pyRadioHeadRF95
export LD_LIBRARY_PATH=${LORA_PATH}
export PYTHONPATH=${LORA_PATH}
server_id=1
client_id=2
tx_msg=Hello
if [ ! -z "$1" ]; then
  server_id=$1
fi
if [ ! -z "$2" ]; then
  client_id=$2
fi
if [ ! -z "$3" ]; then
  tx_msg=$3
fi
echo "set client : ${server_id} ${client_id} ${tx_msg}"
python ${LORA_PATH}/ddboat/rf_reliable_client.py ${server_id} ${client_id} ${tx_msg}
