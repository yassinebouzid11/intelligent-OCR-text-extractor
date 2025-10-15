import os
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from src.ocr import extract_text
from src.file_utils import save_to_txt, save_to_pdf, save_to_docx
from src.config import OUTPUT_DIR
from src.agent_openrouter import ask_openrouter as ask_agent

class OCRCohereApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📄 OCR + Cohere AI Assistant")
        self.root.geometry("850x700")
        self.root.resizable(False, False)
        self.image_path = None
        self.extracted_text = ""
        self.conversation_history = [] 
        self.create_widgets()

    def create_widgets(self):
        tk.Label(self.root, text="OCR + AI Assistant", font=("Helvetica", 18, "bold")).pack(pady=10)

        tk.Button(self.root, text="📂 Select Image", command=self.select_image, width=20, bg="#3b82f6", fg="white").pack(pady=5)
        # tk.Button(self.root, text="🔍 Extract Text", command=self.run_ocr, width=20, bg="#10b981", fg="white").pack(pady=5)


        frame = tk.Frame(self.root)
        frame.pack(pady=5)
        tk.Label(frame, text="Ask Cohere about the text:").grid(row=0, column=0, padx=5)
        self.prompt_entry = tk.Entry(frame, width=50)
        self.prompt_entry.grid(row=0, column=1)
        tk.Button(frame, text="🤖 Ask", command=self.ask_agent, width=10, bg="#9333ea", fg="white").grid(row=0, column=2, padx=5)


        frame_trans = tk.Frame(self.root)
        frame_trans.pack(pady=5)
        tk.Button(frame_trans, text="Translate to FR", command=lambda: self.translate_text('fr'), width=15, bg="#2563eb", fg="white").grid(row=0, column=0, padx=5)
        tk.Button(frame_trans, text="Translate to EN", command=lambda: self.translate_text('en'), width=15, bg="#16a34a", fg="white").grid(row=0, column=1, padx=5)
        tk.Button(frame_trans, text="Translate to AR", command=lambda: self.translate_text('ar'), width=15, bg="#f97316", fg="white").grid(row=0, column=2, padx=5)



        self.text_box = scrolledtext.ScrolledText(self.root, wrap=tk.WORD, width=90, height=25)
        self.text_box.pack(padx=10, pady=10)

        frame2 = tk.Frame(self.root)
        frame2.pack(pady=10)
        tk.Button(frame2, text="💾 Save as TXT", command=self.save_txt, width=15, bg="#6366f1", fg="white").grid(row=0, column=0, padx=5)
        tk.Button(frame2, text="📄 Save as PDF", command=self.save_pdf, width=15, bg="#f59e0b", fg="white").grid(row=0, column=1, padx=5)
        tk.Button(frame2, text="📝 Save as DOCX", command=self.save_docx, width=15, bg="#ef4444", fg="white").grid(row=0, column=2, padx=5)

    def select_image(self):
        self.image_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp *.tiff")]
        )
        if not self.image_path:
            return
        
        self.text_box.delete(1.0, tk.END)
        self.text_box.insert(tk.END, f"Selected image: {os.path.basename(self.image_path)}\n\nExtracting text...\n")
        self.root.update_idletasks()

        try:
            self.extracted_text = extract_text(self.image_path)
            self.text_box.insert(tk.END, f"{self.extracted_text}\n\n✅ Extraction complete.\n")
        except Exception as e:
            messagebox.showerror("OCR Error", f"An error occurred while extracting text:\n{e}")

    def run_ocr(self):
        if not self.image_path:
            messagebox.showwarning("No Image", "Please select an image first.")
            return
        self.text_box.delete(1.0, tk.END)
        self.extracted_text = extract_text(self.image_path)
        self.text_box.insert(tk.END, self.extracted_text)

    def ask_agent(self):
        if not self.extracted_text:
            messagebox.showwarning("No Text", "Please extract text first.")
            return

        user_input = self.prompt_entry.get().strip()
        if not user_input:
            user_input = "Summarize this text."


        self.conversation_history.append({"role": "user", "content": user_input})


        messages = [
            {"role": "system", "content": "You are a helpful assistant that analyzes OCR text."}
        ] + self.conversation_history


        context_prompt = f"Text content:\n{self.extracted_text}\n\nUser request: {user_input}"

        self.text_box.insert(tk.END, f"\n👤 You: {user_input}\n")
        self.text_box.insert(tk.END, "Thinking...\n")

        response = ask_agent(context_prompt)
        self.text_box.insert(tk.END, f"Assistant: {response}\n\n")


        self.conversation_history.append({"role": "assistant", "content": response})



    def translate_text(self, target_lang):
        if not self.extracted_text:
            messagebox.showwarning("No Text", "Please extract text first.")
            return

        prompts = {
            "fr": "Translate the following text into French:",
            "en": "Translate the following text into English:",
            "ar": "Translate the following text into Arabic:",
        }
        prompt = f"{prompts.get(target_lang)}\n\n{self.extracted_text}"
        self.text_box.insert(tk.END, f"\n🌐 Translating to {target_lang.upper()}...\n")

        translation = ask_agent(prompt)
        self.text_box.insert(tk.END, f"{translation}\n\n")

    def save_txt(self): self.save_file(save_to_txt, ".txt")
    def save_pdf(self): self.save_file(save_to_pdf, ".pdf")
    def save_docx(self): self.save_file(save_to_docx, ".docx")



    def save_file(self, save_func, ext):
        if not self.extracted_text:
            messagebox.showwarning("No Text", "Please extract text first.")
            return
        filename = filedialog.asksaveasfilename(
            defaultextension=ext,
            filetypes=[(f"{ext.upper()} files", f"*{ext}")],
            initialdir=OUTPUT_DIR
        )
        if filename:
            save_func(self.extracted_text, filename)
            messagebox.showinfo("Saved", f"File saved as: {filename}")

if __name__ == "__main__":
    root = tk.Tk()
    app = OCRCohereApp(root)
    root.mainloop()
