package ua.craftyrust.core;

import static org.assertj.core.api.Assertions.assertThat;

import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;
import java.util.logging.Handler;
import java.util.logging.LogRecord;
import java.util.logging.Logger;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;
import org.mockbukkit.mockbukkit.MockBukkit;

class SmokeTest {

    private final List<String> logLines = new CopyOnWriteArrayList<>();
    private final Handler capture = new Handler() {
        @Override public void publish(LogRecord record) { logLines.add(record.getMessage()); }
        @Override public void flush() {}
        @Override public void close() {}
    };

    @BeforeEach
    void setUp() {
        Logger.getLogger("").addHandler(capture);
        MockBukkit.mock();
    }

    @AfterEach
    void tearDown() {
        MockBukkit.unmock();
        Logger.getLogger("").removeHandler(capture);
    }

    @Test
    void pluginEnables() {
        CraftyCore plugin = MockBukkit.load(CraftyCore.class);

        assertThat(plugin.isEnabled()).isTrue();
    }

    @Test
    void logsVersionOnEnable() {
        CraftyCore plugin = MockBukkit.load(CraftyCore.class);

        assertThat(logLines).anyMatch(line -> line != null
                && line.contains("CraftyCore " + plugin.getPluginMeta().getVersion() + " enabled"));
    }
}
