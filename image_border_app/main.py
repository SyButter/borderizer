import customtkinter
from tkinter import filedialog
from PIL import Image, ImageOps

class ImageBorderApp(customtkinter.CTk):
    def __init__(self):
        super().__init__()

        self.title("Image Border App")
        self.geometry("800x600")

        # Create widgets
        self.open_button = customtkinter.CTkButton(self, text="Open Image", command=self.open_image)
        self.open_button.pack(pady=10)

        self.image_label = customtkinter.CTkLabel(self, text="")
        self.image_label.pack(pady=10)

        self.aspect_ratio_variable = customtkinter.StringVar(value="1:1")
        self.aspect_ratio_menu = customtkinter.CTkOptionMenu(self, values=["1:1", "4:3", "16:9"],
                                                             variable=self.aspect_ratio_variable,
                                                             command=self.process_image)
        self.aspect_ratio_menu.pack(pady=10)

        self.save_button = customtkinter.CTkButton(self, text="Save Image", command=self.save_image)
        self.save_button.pack(pady=10)

        self.original_image = None
        self.processed_image = None

    def open_image(self):
        file_path = filedialog.askopenfilename()
        if file_path:
            self.original_image = Image.open(file_path)
            self.process_image()

    def display_image(self, image):
        # Resize for display if too large
        max_size = (600, 400)
        display_image = image.copy()
        display_image.thumbnail(max_size)

        ctk_image = customtkinter.CTkImage(light_image=display_image, size=display_image.size)
        self.image_label.configure(image=ctk_image, text="")
        self.image_label.image = ctk_image # Keep a reference

    def process_image(self, *args):
        if self.original_image:
            aspect_ratio_str = self.aspect_ratio_variable.get()
            width_ratio, height_ratio = map(int, aspect_ratio_str.split(':'))

            # Crop to aspect ratio
            img = self.original_image
            target_aspect = width_ratio / height_ratio
            img_aspect = img.width / img.height

            if img_aspect > target_aspect:
                # Image is wider than target, crop width
                new_width = int(target_aspect * img.height)
                left = (img.width - new_width) / 2
                top = 0
                right = (img.width + new_width) / 2
                bottom = img.height
            else:
                # Image is taller than target, crop height
                new_height = int(img.width / target_aspect)
                left = 0
                top = (img.height - new_height) / 2
                right = img.width
                bottom = (img.height + new_height) / 2

            cropped_image = img.crop((left, top, right, bottom))

            # Add white border
            border_size = int(max(cropped_image.width, cropped_image.height) * 0.05) # 5% border
            self.processed_image = ImageOps.expand(cropped_image, border=border_size, fill='white')

            self.display_image(self.processed_image)

    def save_image(self):
        if self.processed_image:
            file_path = filedialog.asksaveasfilename(defaultextension=".png",
                                                    filetypes=[("PNG files", "*.png"),
                                                               ("JPEG files", "*.jpg"),
                                                               ("All files", "*.*")])
            if file_path:
                self.processed_image.save(file_path)

if __name__ == "__main__":
    app = ImageBorderApp()
    app.mainloop()
