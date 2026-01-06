from paramiko.ssh_exception import SSHException
from fabric import Connection
from socket import gaierror
from invoke.exceptions import UnexpectedExit

class Host():
    def __init__(self, host):
        self.host = host

        self.test_connection()
        self.cores = self.get_cores()

    def test_connection(self):
        try:
            conn = Connection(self.host)
            conn.open()
        except (SSHException, gaierror, OSError, UnexpectedExit) as e:
            print(f"Unable to connect to {self.host}: {e}")
            raise ValueError("Connection failed")

    def get_cores(self):
        conn = Connection(self.host)
        result = conn.run('nproc --all', hide=True)
        return int(result.stdout.strip())
