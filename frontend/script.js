fetch("http://54.242.51.61:5000/employees")
.then(response => response.json())
.then(data => {

    let tbody = document.querySelector("tbody");

    data.forEach(employee => {

        let row = `
            <tr>
                <td>${employee.id}</td>
                <td>${employee.name}</td>
                <td>${employee.department}</td>
                <td>${employee.salary}</td>
            </tr>
        `;

        tbody.innerHTML += row;

    });

});
