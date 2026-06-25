document.getElementById('year').textContent = new Date().getFullYear();

async function loadData() {
  try {
    const companyResponse = await fetch('/api/company');
    const company = await companyResponse.json();

    if (document.getElementById('hero-title')) {
      document.getElementById('hero-title').textContent = company.tagline;
    }

    if (document.getElementById('hero-text')) {
      document.getElementById('hero-text').textContent = `${company.name} connects buyers, investors, and landowners with reliable property opportunities and professional registration support across Kenya, including the Western Region.`;
    }

    if (document.getElementById('about-text')) {
      document.getElementById('about-text').textContent = `${company.name} is a trusted real estate and property solutions company in Kenya. We support individuals, families, and investors who need land, homes, or commercial properties, and we also assist with property registration services to make ownership and transactions smoother and more secure.`;
    }

    const servicesResponse = await fetch('/api/services');
    const services = await servicesResponse.json();
    const servicesGrid = document.getElementById('services-grid');
    if (servicesGrid) {
      servicesGrid.innerHTML = services.map(service => `
        <article class="card">
          <h3>${service.title}</h3>
          <p>${service.description}</p>
        </article>
      `).join('');
    }

    const landsResponse = await fetch('/api/lands');
    const lands = await landsResponse.json();
    const landsGrid = document.getElementById('lands-grid');
    if (landsGrid) {
      landsGrid.innerHTML = lands.map(land => `
        <article class="card">
          <h3>${land.title}</h3>
          <p>${land.details}</p>
        </article>
      `).join('');
    }

    const contactsResponse = await fetch('/api/contacts');
    const contacts = await contactsResponse.json();
    const contactDetails = document.getElementById('contact-details');
    if (contactDetails) {
      const contactHtml = contacts.map(contact => `<p><strong>${contact.name}:</strong> ${contact.phone}</p>`).join('');
      contactDetails.innerHTML = `
        ${contactHtml}
        <a href="mailto:SADEWINLIMITED7@GMAIL.COM">SADEWINLIMITED7@GMAIL.COM</a>
        <p><strong>Location:</strong> Bungoma, Bungoma South, Moi Avenue Street, Beadon House</p>
        <p><strong>Postal Address:</strong> P.O. Box 000, 50102 - Mumias</p>
      `;
    }
  } catch (error) {
    console.error('Failed to load data:', error);
  }
}

loadData();
