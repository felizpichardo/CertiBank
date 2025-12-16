const select = document.getElementById('observacionesSelect');
const fechaContainer = document.getElementById('fechaContainer');
const observacionesPersonalizada = document.getElementById('observacionesPersonalizada');

const cedula = document.getElementById('cedula');
const usuario = document.getElementById('usuario');
const result = document.getElementById('result');

select.addEventListener('change', () => {
    fechaContainer.classList.add('d-none');
    observacionesPersonalizada.classList.add('d-none');

    if (select.value === 'fecha_personalizada') {
        fechaContainer.classList.remove('d-none');
    }

    if (select.value === 'Otra') {
        observacionesPersonalizada.classList.remove('d-none');
    }
});

document.getElementById('certForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    let observaciones = select.value;

    if (observaciones === 'fecha_personalizada') {
        const fecha = document.getElementById('fechaCorte').value;
        observaciones = `Certificación emitida con corte al ${new Date(fecha).toLocaleDateString('es-DO')}.`;
    }

    if (observaciones === 'Otra') {
        observaciones = document.getElementById('observacionesText').value;
    }

    const payload = {
        cedula: cedula.value.trim(),
        usuario: usuario.value.trim(),
        observaciones
    };

    try {
        const res = await fetch("http://localhost:8000/api/generar_certificacion", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload)
        });

        const data = await res.json();

        if (!res.ok) throw new Error(data.detail);

        result.innerHTML = `
            <div class="alert alert-success">
                <strong>Certificación generada correctamente</strong><br>
                <a href="http://localhost:8000${data.pdf_url}" 
                target="_blank"
                class="btn btn-success mt-2">
                Ver PDF
                </a>
            </div>`;
    } catch (error) {
        result.innerHTML = `
            <div class="alert alert-danger">
                ${error.message}
            </div>`;
    }
});
