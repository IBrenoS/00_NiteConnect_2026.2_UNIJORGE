package br.edu.unijorge.niteconnect;

import br.edu.unijorge.niteconnect.members.application.MemberDirectory;
import br.edu.unijorge.niteconnect.shared.api.ApiException;
import org.junit.jupiter.api.Test;

import static org.assertj.core.api.Assertions.assertThatCode;
import static org.assertj.core.api.Assertions.assertThatThrownBy;

class MemberDirectoryEmailValidationTest {
    @Test void acceptsBothInstitutionalDomainsWithoutCaseSensitivity() {
        assertThatCode(() -> MemberDirectory.validate("Yasmin Luize", "yasmin@unijorge.com.br")).doesNotThrowAnyException();
        assertThatCode(() -> MemberDirectory.validate("Yasmin Luize", "Yasmin@UNIJORGE.PRO.BR")).doesNotThrowAnyException();
    }

    @Test void rejectsUnregisteredEmailDomains() {
        assertThatThrownBy(() -> MemberDirectory.validate("Yasmin Luize", "yasmin@example.com"))
                .isInstanceOf(ApiException.class);
    }
}
