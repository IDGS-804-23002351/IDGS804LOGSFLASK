from flask_admin.contrib import sqla

class UserAdmin(sqla.ModelView):
    column_display_pk = True  # Muestra el ID
    column_list = ('id', 'name', 'email', 'active')

class RoleAdmin(sqla.ModelView):
    column_display_pk = True
    column_list = ('id', 'name', 'description')