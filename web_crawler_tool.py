import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, parse_qs
import re

class WebCrawlerTool:
    def __init__(self, root):
        self.root = root
        self.root.title("Simple Web Crawler Tool")
        self.root.geometry("700x600")
        self.root.configure(bg="#1c1c1c")
        self.img = tk.PhotoImage(file='img.png')
        root.iconphoto(False, self.img)

        # Add gradient effect to the background
        self.canvas = tk.Canvas(root, width=700, height=600)
        self.canvas.pack(fill="both", expand="true")
        self.gradient_background()
        
        # Title Label
        self.title_label = tk.Label(root, text="Web Crawler Tool", font=("Georgia", 28, "bold"), bg="#2f4b69", fg="#ecf0f1")
        self.title_label.place(relx=0.5, rely=0.1, anchor="center")

        # Creator Label
        self.creator_label = tk.Label(root, text="Created by Kalpesh Parashar", font=("Georgia", 8, "italic"), bg="#2f4b69", fg="#bdc3c7")
        self.creator_label.place(relx=0.5, rely=0.16, anchor="center")

        # Separator object
        self.separator = ttk.Separator(root, orient='horizontal')
        self.separator.place(relx=0, rely=0.225, relwidth=1, relheight=0.001)

        # URL Entry
        self.url_label = tk.Label(root, text="Enter Application URL :", font=("Georgia", 14), bg="#2c3e50", fg="#ecf0f1")
        self.url_label.place(relx=0.25, rely=0.325, anchor="center")

        self.url_entry = tk.Entry(root, width=30, font=("Georgia", 13))
        self.url_entry.place(relx=0.625, rely=0.325, anchor="center")

        # Example Label
        self.creator_label = tk.Label(root, text="Example: https://www.example.com", font=("Georgia", 8, "italic"), bg="#2c3e50", fg="#bdc3c7")
        self.creator_label.place(relx=0.56, rely=0.37, anchor="center")

        # Start Crawling Button with rounded corners
        self.crawl_button = tk.Button(root, text="Start Crawling", font=("Georgia", 15), bg="#27ae60", fg="white", command=self.start_crawling, relief="flat")
        self.crawl_button.configure(highlightbackground="#1c1c1c", bd=0, padx=10, pady=5)
        self.crawl_button.bind("<Enter>", self.on_button_hover)
        self.crawl_button.bind("<Leave>", self.on_button_leave)
        self.crawl_button.place(relx=0.5, rely=0.50, anchor="center")

        # Separator object
        self.separator = ttk.Separator(root, orient='horizontal')
        self.separator.place(relx=0, rely=0.58, relwidth=1, relheight=0.001)

        # Status Label
        self.status_label = tk.Label(root, text="", font=("Georgia", 13), bg="#2f4b69", fg="#ecf0f1")
        self.status_label.place(relx=0.5, rely=0.63, anchor="center")

        # Separator object
        self.separator = ttk.Separator(root, orient='horizontal')
        self.separator.place(relx=0, rely=0.68, relwidth=1, relheight=0.001)

        # Instructions Subheading
        self.instructions_heading = tk.Label(root, text="Important Info:", font=("Georgia", 15, "bold"), bg="#1c1c1c", fg="#ecf0f1")
        self.instructions_heading.place(relx=0.15, rely=0.75, anchor="center")
        
        # Instructions Label with bullet points
        self.instructions_label = tk.Label(root, text="\u2022 The URL should be in the format: http:// or https://\n\u2022 Output file name will follow the format: <URL_domain>_crawl_output.txt\n\u2022 Output file will be saved in the current directory\n\u2022 Avoid entering invalid or unreachable URLs.",font=("Georgia", 11), bg="#1c1c1c", fg="#bdc3c7", justify="left", anchor="w")
        self.instructions_label.place(relx=0.075, rely=0.8, anchor="nw")

    def gradient_background(self):
        self.canvas.create_rectangle(0, 0, 1920, 135, fill="#2f4b69", outline="")
        self.canvas.create_rectangle(0, 135, 1920, 349, fill="#2c3e50", outline="")
        self.canvas.create_rectangle(0, 349, 1920, 407.5, fill="#2f4b69", outline="")
        self.canvas.create_rectangle(0, 407.5, 1920, 1080, fill="#1c1c1c", outline="")
        self.canvas.bind("<Configure>", self.on_resize)

    def on_resize(self, event):
        self.canvas.delete("all")
        self.gradient_background()

    def on_button_hover(self, event):
        self.crawl_button.configure(bg="#2ecc71")

    def on_button_leave(self, event):
        self.crawl_button.configure(bg="#27ae60")

    def generate_output_file_name(self, url):
        sanitized_url = re.sub(r"[^a-zA-Z0-9]", "_", urlparse(url).netloc)
        return f"{sanitized_url}_crawl_output.txt"

    def start_crawling(self):
        url = self.url_entry.get()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return

        output_file = self.generate_output_file_name(url)

        try:
            self.status_label.config(text="Crawling in progress...")
            self.root.update()

            response = requests.get(url)
            soup = BeautifulSoup(response.text, 'html.parser')

            with open(output_file, "w") as file:
                file.write(f"Crawled URL: {url}\n")
                file.write("="*50 + "\n\n")

                for link in soup.find_all('a', href=True):
                    href = link['href']
                    parsed_url = urlparse(href)
                    params = parse_qs(parsed_url.query)

                    file.write(f"Full URL: {href}\n")
                    file.write(f"Base URL: {parsed_url.netloc}\n")
                    file.write(f"Path: {parsed_url.path}\n")
                    file.write(f"Parameters:\n")
                    for key, value in params.items():
                        file.write(f"  {key}: {', '.join(value)}\n")
                    file.write("-"*50 + "\n\n")

            self.status_label.config(text=f"Crawling completed! Results saved to {output_file}")
            messagebox.showinfo("Success", f"Crawling completed! Results saved to {output_file}")

        except Exception as e:
            self.status_label.config(text="")
            messagebox.showerror("Error", f"An error occurred: {str(e)}")

if __name__ == "__main__":
    root = tk.Tk()
    app = WebCrawlerTool(root)
    root.mainloop()
