class Application():
    def __init__(self, title_text, description_text, volume_num):
        self.title = title_text
        self.description = description_text
        self.volume = volume_num
    def print_info(self):
        print('Application', self.title)
        print('Description:', self.description)
        print('Application size:', self.volume)

my_app = Application('Winner Identifier', 'Display a random participant’s number', 50)
my_app.print_info()
