from MVC_03_controller import ShoesController
from  MVC_02_view import ShoesView

if __name__ == '__main__':
    controller = ShoesController("Андрей")
    view = ShoesView(controller)
    view.run_interactive_menu()