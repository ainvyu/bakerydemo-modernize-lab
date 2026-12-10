"""도메인별 Factory. 기준: harness/TEST_STANDARDS.md 3절. 패키지 없이 함수로 만든다.

기본값을 모두 갖춘 한 줄 생성 함수 + 키워드 인자 재정의. 의존 데이터는 없으면 만들고 있으면 재사용한다.
"""

from .blog import make_blog_post, make_blog_posts  # noqa: F401
from .breads import make_bread, make_breads  # noqa: F401
from .contact import valid_contact  # noqa: F401
from .locations import make_location  # noqa: F401
