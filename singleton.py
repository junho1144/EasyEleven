class Singleton:
    """Singleton 패턴: 프로그램 전체에서 인스턴스를 단 하나만 유지한다."""

    _instance = None        # 유일한 인스턴스를 보관하는 클래스 변수
    _allow_create = False   # get_instance() 내부에서만 생성을 허용하는 플래그

    def __new__(cls):
        # 생성자 직접 호출(Singleton()) 차단
        if not cls._allow_create:
            raise RuntimeError("Singleton()으로 직접 생성할 수 없습니다. get_instance()를 사용하세요.")
        return super().__new__(cls)

    def __init__(self):
        self.counter = 0    # 공유 상태 확인용 카운터

    @classmethod
    def get_instance(cls):
        if cls._instance is None:       # 처음 요청할 때만 생성
            cls._allow_create = True
            cls._instance = cls()
            cls._allow_create = False
        return cls._instance            # 이후에는 항상 같은 객체 반환
