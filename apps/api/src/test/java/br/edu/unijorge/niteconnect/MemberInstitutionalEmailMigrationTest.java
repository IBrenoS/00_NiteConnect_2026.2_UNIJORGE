package br.edu.unijorge.niteconnect;

import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.springframework.dao.DataAccessException;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.DriverManagerDataSource;
import org.testcontainers.junit.jupiter.Container;
import org.testcontainers.junit.jupiter.Testcontainers;
import org.testcontainers.postgresql.PostgreSQLContainer;

import static org.assertj.core.api.Assertions.assertThat;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

@Testcontainers
class MemberInstitutionalEmailMigrationTest {
    @Container
    static final PostgreSQLContainer postgres = new PostgreSQLContainer("postgres:17-alpine");

    @Test
    void upgradesExistingMembersAndAllowsBothInstitutionalEmailDomains() {
        var dataSource = new DriverManagerDataSource(
                postgres.getJdbcUrl(), postgres.getUsername(), postgres.getPassword());
        Flyway.configure().dataSource(dataSource).locations("classpath:Migrations").target("56").load().migrate();

        var jdbc = new JdbcTemplate(dataSource);
        jdbc.update("insert into nite_connect.members(id,name,institutional_email,status) values (?::uuid,?,?,?)",
                "10000000-0000-4000-8000-000000000001", "Cadastro existente", "existente@unijorge.com.br", "ATIVO");

        var upgraded = Flyway.configure().dataSource(dataSource).locations("classpath:Migrations").load();
        assertThat(upgraded.migrate().migrationsExecuted).isEqualTo(1);
        upgraded.validate();
        assertThat(jdbc.queryForObject("select count(*) from nite_connect.members", Long.class)).isEqualTo(1);

        jdbc.update("insert into nite_connect.members(id,name,institutional_email,status) values (?::uuid,?,?,?)",
                "10000000-0000-4000-8000-000000000002", "Novo cadastro", "novo@unijorge.pro.br", "PENDENTE_INGRESSO");
        jdbc.update("insert into nite_connect.members(id,name,institutional_email,status) values (?::uuid,?,?,?)",
                "10000000-0000-4000-8000-000000000004", "Novo cadastro com domínio original", "novo@unijorge.com.br", "PENDENTE_INGRESSO");
        assertThatThrownBy(() -> jdbc.update(
                "insert into nite_connect.members(id,name,institutional_email,status) values (?::uuid,?,?,?)",
                "10000000-0000-4000-8000-000000000003", "Domínio inválido", "novo@example.com", "PENDENTE_INGRESSO"))
                .isInstanceOf(DataAccessException.class);
        assertThat(jdbc.queryForObject("select count(*) from nite_connect.members", Long.class)).isEqualTo(3);
    }
}
