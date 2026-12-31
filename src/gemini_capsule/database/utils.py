from gemini_serpens.request import ClientTLSCertificate
from sqlalchemy.orm import Session

from gemini_capsule.database.models import User


def get_user(session: Session, client_tls_certificate: ClientTLSCertificate) -> User:
    user = (
        session.query(User)
        .filter_by(id=client_tls_certificate.fingerprint)
        .one_or_none()
    )
    if user is None:
        user = User(id=client_tls_certificate.fingerprint)
        session.add(user)
        session.commit()

    return user
