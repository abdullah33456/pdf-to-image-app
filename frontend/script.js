document.getElementById('uploadForm').addEventListener('submit', async (e) => {
  e.preventDefault();
  const fileInput = document.getElementById('pdfFile');
  const formData = new FormData();
  formData.append('file', fileInput.files[0]);

  const response = await fetch('/upload', {
    method: 'POST',
    body: formData
  });

  const data = await response.json();
  const output = document.getElementById('output');
  output.innerHTML = '';

  if (data.images) {
    data.images.forEach(src => {
      const img = document.createElement('img');
      img.src = '/' + src;
      output.appendChild(img);
    });
  } else {
    output.innerText = data.error || 'Something went wrong';
  }
});
