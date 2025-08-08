from pdf2image import convert_from_path
import os

def convert_pdf_to_images(pdf_path, output_folder):
    images = convert_from_path(pdf_path)
    image_paths = []

    for i, image in enumerate(images):
        filename = os.path.splitext(os.path.basename(pdf_path))[0]
        image_filename = f"{filename}_page_{i + 1}.png"
        image_path = os.path.join(output_folder, image_filename)
        image.save(image_path, "PNG")
        image_paths.append(f"static/images/{image_filename}")

    return image_paths
