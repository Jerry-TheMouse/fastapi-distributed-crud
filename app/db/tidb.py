import pymysql
from app.core.config import TIDB_URL

def get_tidb_connection():
    """
    Connect to TiDB.
    """
    if not TIDB_URL:
        raise Exception("TIDB_URL not set")

    return pymysql.connect(
        host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        port=4000,
        user="zTHRSRSyE22ERB6.root",
        password="WgA5f7s8B7oPcHhW",
        database="test",
        ssl={"ssl": {}}
    )