import logging
import time
from apscheduler.schedulers.background import BackgroundScheduler

# basic config ------ 
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

# 매일 오전 9시 실행 (중복 실행 방지, 놓친 작업 5분 내 보완 실행)
    scheduler.add_job(
        batch_job,
        trigger="cron",
        hour=9,
        minute=0,
        id="daily_batch",
        replace_existing=True,
        max_instances=1,
        coalesce=True,
        misfire_grace_time=300,
    )

def shutdown_handler(signum, frame):
    logger.info("종료 신호(%s) 수신, 스케줄러 종료 중...", signum)
    scheduler.shutdown(wait=False)
    sys.exit(0)


# 배치잡 & 완료  ---------- 2026.12.20
def batch_job():
    logging.info("배치 작업 시작")
    # 여기에 수집/정제/적재 로직 작성
    time.sleep(1)
    logging.info("배치 작업 완료")

# main call
def main():
    scheduler = BackgroundScheduler(timezone="Asia/Seoul")

    # 매일 오전 9시 실행 (중복 실행 방지, 놓친 작업 5분 내 보완 실행)
    scheduler.add_job(
        batch_job,
        trigger="cron",
        hour=9,
        minute=0,
        id="daily_batch",
        replace_existing=True,
        max_instances=1,
        coalesce=True,
        misfire_grace_time=300,
    )

    # 30분 간격 실행  - 잡 스케쥴러
    # scheduler.add_job(batch_job, trigger="interval", minutes=30, id="interval_batch")

    scheduler.start()
    logging.info("스케줄러 실행 중 (Ctrl+C로 종료)")

    try:
        while True:
            time.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        logging.info("스케줄러 종료")

if __name__ == "__main__":
    main()