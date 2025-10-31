from mvc.extensions import app
from mvc.auth import routes
import mvc.models
from mvc.extensions import engine
from mvc.models.user import Base
from mvc.controllers import user_controller


def init_db():
    Base.metadata.create_all(bind=engine)


init_db()

app.register_blueprint(routes.bp)
app.register_blueprint(user_controller.bp)
