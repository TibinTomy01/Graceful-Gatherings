function vendoreditpop(x) {
    // alert('helooo')
    $.ajax({
        type: "POST",
        url: " http://127.0.0.1:8000/vendoredit/",
        data: {
            'eid': x
        },
        datatype: "json",
        success: function (data) {
            document.getElementById('editid').value = data.editid;
            document.getElementById('fullname').value = data.fullname;
            document.getElementById('email').value = data.email;
            document.getElementById('mobile').value = data.mobile;
            document.getElementById('services').value = data.services;
            document.getElementById('status').value = data.status;
            $('#modal-lg').modal('show')
        },
        error: function (error) {
            console.log(error);
        }
    })

}

function vendorupdate() {
    document.getElementById('updatebutton').innerHTML = 'loading..'
    var vendorid = document.getElementById("editid").value;
    var fullname = document.getElementById("fullname").value;
    var email = document.getElementById("email").value;
    var mobile = document.getElementById("mobile").value;
    var services = document.getElementById("services").value;
    var status = document.getElementById("status").value;

    $.ajax({
        type: "POST",
        url: " http://127.0.0.1:8000/vendordupdate/",
        data: {
            'eid': vendorid,
            'fullname': fullname,
            'email': email,
            'mobile': mobile,
            'services': services,
            'status': status,
        },
        datatype: "json",
        success: function (data) {

            console.log("updated successfully:", data);

            $("#modal-default").modal("hide");
            document.getElementById('updatebutton').innerHTML = 'update'
            location.reload();
        },
        error: function (error) {
            console.error("Error updating department:", error);
        },

    });
}



function del(id) {
    document.getElementById('btndelete').value = id
    $('#mb-remove-row').modal('show')
}
function vendordelete() {
    document.getElementById('confirmDelete').innerHTML = "deleting..."
    id = document.getElementById('btndelete').value
    $.ajax({
        type: "POST",
        url: "http://127.0.0.1:8000/vendordelete/",
        data: {
            'id': id
        },
        datatype: "json",
        success: function (data) {
            document.getElementById('confirmDelete').innerHTML = 'delete'
            location.reload(true)
        },
        error: function (error) {
            console.log(error);
        }
    });
}