
@load base/frameworks/notice

module TPT_OT_Monitor;

export {
    redef enum Notice::Type += {
        Unauthorized_Corp_To_Terminal_Admin
    };

    const corp_it_subnets: set[subnet] = {
        172.16.0.0/16
    } &redef;

    const terminal_protected_zones: set[subnet] = {
        10.1.20.0/24, 10.1.30.0/24,
        10.2.20.0/24, 10.2.30.0/24,
        10.3.20.0/24, 10.3.30.0/24,
        10.4.20.0/24, 10.4.30.0/24,
        10.5.20.0/24, 10.5.30.0/24
    } &redef;

    const admin_ports: set[port] = {
        445/tcp, 3389/tcp, 5985/tcp, 5986/tcp
    } &redef;
}

event new_connection(c: connection) {
    if ( c$id$orig_h in corp_it_subnets &&
         c$id$resp_h in terminal_protected_zones &&
         c$id$resp_p in admin_ports ) {

        NOTICE([
            $note = Unauthorized_Corp_To_Terminal_Admin,
            $conn = c,
            $msg = fmt(
                "SOC-PORT-01: %s -> %s:%s",
                c$id$orig_h,
                c$id$resp_h,
                c$id$resp_p
            )
        ]);
    }
}
