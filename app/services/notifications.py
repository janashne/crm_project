import threading, time, logging

logger = logging.getLogger(__name__)

def _send(task_id, status):
    time.sleep(2)
    logger.info("NOTIFY: task %s -> %s", task_id, status)
    print(f"NOTIFY: task {task_id} -> {status}", flush=True)

def notify_task_status(task_id, status):
    threading.Thread(target=_send, args=(task_id, status), daemon=True).start()